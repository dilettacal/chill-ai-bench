import requests


def test_quickscribe_generate():
    """Test the QuickScribe generate endpoint (returns markdown + HTML)."""
    url = "http://localhost:8000/api/quickscribe"
    data = {
        "title": "Q4 Planning Meeting",
        "notes": "Discussed Q4 roadmap. Mobile app delayed to November. Focus on web platform. Budget concerns raised.",
    }

    print("🚀 Testing QuickScribe Generate API")
    print("=" * 50)

    try:
        response = requests.post(url, json=data)
        response.raise_for_status()

        result = response.json()
        print("📝 Markdown Output:")
        print("-" * 30)
        print(result["markdown"])
        print("-" * 30)
        print("🌐 HTML Output:")
        print("-" * 30)
        print(result["html"])
        print("=" * 50)
        print("✅ Generate test completed!")

    except requests.exceptions.ConnectionError:
        print(
            "❌ Could not connect to API. Make sure the server is running on http://localhost:8000"
        )
    except Exception as e:
        print(f"❌ Test failed: {e}")


def test_quickscribe_stream():
    """Test the QuickScribe stream endpoint."""
    url = "http://localhost:8000/api/quickscribe/stream"
    data = {
        "title": "Quick Test Meeting",
        "notes": "Short test meeting to verify streaming works.",
    }

    print("\n🚀 Testing QuickScribe Stream API")
    print("=" * 50)

    try:
        response = requests.post(url, json=data, stream=True)
        response.raise_for_status()

        print("📡 Streaming output:")
        print("-" * 30)
        for line in response.iter_lines():
            if line:
                decoded = line.decode("utf-8")
                if decoded.startswith("data: "):
                    content = decoded[6:]  # Remove 'data: ' prefix
                    if content.strip():
                        print(content, end="")

        print("\n" + "=" * 50)
        print("✅ Stream test completed!")

    except requests.exceptions.ConnectionError:
        print(
            "❌ Could not connect to API. Make sure the server is running on http://localhost:8000"
        )
    except Exception as e:
        print(f"❌ Test failed: {e}")


def test_quickscribe_api():
    """Run all QuickScribe tests."""
    test_quickscribe_generate()
    test_quickscribe_stream()


if __name__ == "__main__":
    test_quickscribe_api()
