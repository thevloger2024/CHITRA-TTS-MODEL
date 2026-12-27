from __future__ import annotations
import unittest
try:
    import torch
except ModuleNotFoundError as exc:
    if exc.name != "torch": raise
    raise unittest.SkipTest("Run the dedicated optional PyTorch neural component workflow.") from exc
from chitra_tts.neural import TextEncoder, TextEncoderConfig
from chitra_tts.neural.alignment import maximum_monotonic_path
from chitra_tts.neural.posterior_encoder import AudioPosteriorEncoder
from chitra_tts.neural.vocoder import ChitraWaveformGenerator

class PosteriorEncoderTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(20261227)
        self.encoder = AudioPosteriorEncoder(feature_channels=6, hidden_channels=24,
            latent_channels=12, num_layers=2, kernel_size=5, dropout=0.0)
    def test_returns_hidden_posterior_and_latent_shapes(self):
        x=torch.randn(2,7,6); x[1,5:]=0
        r=self.encoder(x,torch.tensor([7,5]),sample=False)
        self.assertEqual(tuple(r.hidden_states.shape),(2,7,24))
        self.assertEqual(tuple(r.posterior_mean.shape),(2,7,12))
        self.assertEqual(tuple(r.posterior_log_scale.shape),(2,7,12))
        self.assertEqual(tuple(r.latent.shape),(2,7,12))
        self.assertEqual(tuple(r.valid_mask.shape),(2,7))
        self.assertTrue(torch.equal(r.latent,r.posterior_mean))
    def test_padding_is_zero_in_all_posterior_outputs(self):
        x=torch.randn(1,5,6); x[:,3:]=0
        r=self.encoder(x,torch.tensor([3]),sample=False)
        for v in (r.hidden_states,r.posterior_mean,r.posterior_log_scale,r.latent):
            self.assertTrue(torch.equal(v[:,3:],torch.zeros_like(v[:,3:])))
        self.assertTrue(torch.equal(r.valid_mask,torch.tensor([[True,True,True,False,False]])))
    def test_reparameterized_sampling_is_finite_and_seedable(self):
        x=torch.randn(1,4,6)
        a=self.encoder(x,torch.tensor([4]),sample=True,generator=torch.Generator().manual_seed(99))
        b=self.encoder(x,torch.tensor([4]),sample=True,generator=torch.Generator().manual_seed(99))
        self.assertTrue(torch.equal(a.latent,b.latent))
        self.assertTrue(torch.isfinite(a.latent).all())
        self.assertFalse(torch.equal(a.latent,a.posterior_mean))
    def test_posterior_log_scale_is_clamped(self):
        r=self.encoder(torch.randn(1,3,6),torch.tensor([3]),sample=False)
        self.assertTrue(torch.all(r.posterior_log_scale>=-7.0))
        self.assertTrue(torch.all(r.posterior_log_scale<=2.0))
    def test_rejects_nonzero_right_padding(self):
        with self.assertRaisesRegex(ValueError,"zero-padded"):
            self.encoder(torch.randn(1,4,6),torch.tensor([2]),sample=False)
    def test_rejects_non_finite_features(self):
        x=torch.randn(1,3,6); x[0,1,0]=float("nan")
        with self.assertRaisesRegex(ValueError,"finite"):
            self.encoder(x,torch.tensor([3]),sample=False)
    def test_rejects_invalid_shapes_lengths_and_sample_flag(self):
        with self.assertRaises(ValueError): self.encoder(torch.randn(1,3,5),torch.tensor([3]),sample=False)
        with self.assertRaises(ValueError): self.encoder(torch.randn(1,3,6),torch.tensor([0]),sample=False)
        with self.assertRaises(TypeError): self.encoder(torch.randn(1,3,6),torch.tensor([3]),sample=1)
    def test_gradient_flows_through_posterior_encoder(self):
        x=torch.randn(1,5,6,requires_grad=True)
        r=self.encoder(x,torch.tensor([5]),sample=False)
        r.posterior_mean.square().mean().backward()
        self.assertIsNotNone(x.grad); self.assertGreater(x.grad.abs().sum().item(),0.0)
        self.assertGreater(self.encoder.posterior_projection.weight.grad.abs().sum().item(),0.0)

class MonotonicAlignmentTests(unittest.TestCase):
    def test_each_audio_frame_gets_one_monotonic_text_assignment(self):
        s=torch.tensor([[[8.,8.,1.,0.,0.],[0.,0.,9.,9.,0.],[0.,0.,0.,0.,10.]]])
        p=maximum_monotonic_path(s,torch.tensor([3]),torch.tensor([5]))
        self.assertEqual(tuple(p.shape),(1,3,5))
        self.assertTrue(torch.equal(p.sum(1),torch.ones(1,5)))
        self.assertTrue(torch.all(p.sum(2)>0))
        t=p[0].argmax(0); self.assertTrue(torch.all(t[1:]>=t[:-1]))
    def test_batched_alignment_masks_padded_regions(self):
        p=maximum_monotonic_path(torch.zeros(2,4,6),torch.tensor([3,2]),torch.tensor([6,4]))
        self.assertTrue(torch.equal(p[0].sum(0),torch.ones(6)))
        self.assertTrue(torch.equal(p[1,:,:4].sum(0),torch.ones(4)))
        self.assertEqual(p[1,:,4:].count_nonzero().item(),0)
        self.assertEqual(p[1,2:,:].count_nonzero().item(),0)
    def test_tie_breaking_is_deterministic(self):
        s=torch.zeros(1,3,5)
        self.assertTrue(torch.equal(maximum_monotonic_path(s,torch.tensor([3]),torch.tensor([5])),
                                    maximum_monotonic_path(s,torch.tensor([3]),torch.tensor([5]))))
    def test_alignment_is_non_differentiable(self):
        s=torch.randn(1,2,3,requires_grad=True)
        p=maximum_monotonic_path(s,torch.tensor([2]),torch.tensor([3]))
        self.assertFalse(p.requires_grad); self.assertTrue(s.requires_grad)
    def test_rejects_audio_shorter_than_text(self):
        with self.assertRaisesRegex(ValueError,"audio_lengths must be >= text_lengths"):
            maximum_monotonic_path(torch.zeros(1,3,2),torch.tensor([3]),torch.tensor([2]))
    def test_rejects_non_finite_valid_scores(self):
        s=torch.zeros(1,2,3); s[0,0,1]=float("inf")
        with self.assertRaisesRegex(ValueError,"must be finite"):
            maximum_monotonic_path(s,torch.tensor([2]),torch.tensor([3]))

class ChitraWaveformGeneratorTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(20261228)
        self.generator=ChitraWaveformGenerator(latent_channels=12,upsample_rates=(2,3),initial_channels=32)
    def test_waveform_length_matches_upsampling_factor(self):
        x=torch.randn(2,5,12); x[1,3:]=0
        r=self.generator(x,torch.tensor([5,3]))
        self.assertEqual(self.generator.upsample_factor,6)
        self.assertEqual(tuple(r.samples.shape),(2,1,30))
        self.assertEqual(r.lengths.tolist(),[30,18])
        self.assertTrue(torch.all(r.samples.abs()<=1.0))
        self.assertEqual(r.samples[1,:,18:].count_nonzero().item(),0)
    def test_waveform_generator_supports_configurable_output_channels(self):
        g=ChitraWaveformGenerator(latent_channels=8,upsample_rates=(2,2),initial_channels=32,output_channels=2)
        r=g(torch.randn(1,3,8),torch.tensor([3]))
        self.assertEqual(tuple(r.samples.shape),(1,2,12))
    def test_waveform_gradients_reach_latents_and_generator_weights(self):
        x=torch.randn(1,4,12,requires_grad=True)
        r=self.generator(x,torch.tensor([4])); r.samples.square().mean().backward()
        self.assertIsNotNone(x.grad); self.assertGreater(x.grad.abs().sum().item(),0.0)
        self.assertGreater(self.generator.input_projection.weight.grad.abs().sum().item(),0.0)
    def test_rejects_bad_rates_shapes_and_nonzero_padding(self):
        with self.assertRaises(ValueError): ChitraWaveformGenerator(latent_channels=8,upsample_rates=(),initial_channels=32)
        with self.assertRaises(ValueError): ChitraWaveformGenerator(latent_channels=8,upsample_rates=(2,1),initial_channels=32)
        with self.assertRaises(ValueError): self.generator(torch.randn(1,4,12),torch.tensor([2]))
        with self.assertRaises(ValueError): self.generator(torch.randn(1,4,11),torch.tensor([4]))

class JointPrimitiveIntegrationTests(unittest.TestCase):
    def test_text_posterior_alignment_and_vocoder_connect(self):
        torch.manual_seed(20261229)
        te=TextEncoder(TextEncoderConfig(vocab_size=24,hidden_channels=16,latent_channels=12,
            num_layers=1,num_heads=4,max_sequence_length=8,dropout=0.0))
        pe=AudioPosteriorEncoder(feature_channels=6,hidden_channels=16,latent_channels=12,num_layers=1,dropout=0.0)
        voc=ChitraWaveformGenerator(latent_channels=12,upsample_rates=(2,2),initial_channels=32)
        tokens=torch.tensor([[1,2,3,0],[4,5,0,0]],dtype=torch.long)
        tl=torch.tensor([3,2],dtype=torch.long)
        features=torch.randn(2,6,6); features[1,5:]=0
        al=torch.tensor([6,5],dtype=torch.long)
        prior=te(tokens,tl); posterior=pe(features,al,sample=False)
        scores=torch.bmm(prior.hidden_states,posterior.hidden_states.transpose(1,2))
        path=maximum_monotonic_path(scores,tl,al)
        expanded=torch.bmm(path.transpose(1,2),prior.prior_mean)
        self.assertEqual(tuple(expanded.shape),tuple(posterior.posterior_mean.shape))
        self.assertTrue(torch.isfinite(expanded).all())
        waveform=voc(posterior.latent,al)
        self.assertEqual(tuple(waveform.samples.shape),(2,1,24))
        self.assertEqual(waveform.lengths.tolist(),[24,20])
        self.assertTrue(torch.isfinite(waveform.samples).all())

if __name__ == "__main__": unittest.main()
