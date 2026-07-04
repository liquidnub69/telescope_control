import cv2


class ImageLoader:

    def load(self, filename):

        image = cv2.imread(
            filename,
            cv2.IMREAD_COLOR,
        )

        if image is None:

            raise FileNotFoundError(
                f"Cannot open {filename}"
            )

        return image

    def size(self, image):

        height, width = image.shape[:2]

        return width, height

    def show(
        self,
        window_name,
        image,
    ):

        cv2.imshow(
            window_name,
            image,
        )

        cv2.waitKey(0)

        cv2.destroyAllWindows()