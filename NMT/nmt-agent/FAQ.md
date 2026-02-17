# Frequently Asked Questions

## Q: Is this really free?
**A**: Yes, 100% free. All models, datasets, and tools are open-source. Deployment on AWS Free Tier costs $0.00/month.

## Q: What languages are supported?
**A**: 300+ language pairs via MarianNMT, 50 languages via mBART-50. Add more by downloading free models from Hugging Face.

## Q: Can I use this commercially?
**A**: Yes, MIT license allows commercial use.

## Q: How accurate is it?
**A**: Comparable to commercial systems for high-resource pairs. For low-resource languages, use few-shot fine-tuning.

## Q: Do I need a GPU?
**A**: No, CPU-only training and inference supported. GPU optional for faster training.

## Q: How do I add a new language?
**A**: Download a free model from Hugging Face, add to `models/` directory, update agent configuration.

## Q: Can I deploy offline?
**A**: Yes, download models once, then run completely offline.

## Q: What about data privacy?
**A**: No data collection. All processing happens locally or on your infrastructure.

## Q: How do I contribute?
**A**: See CONTRIBUTING.md. All contributions must maintain $0.00 cost constraint.
