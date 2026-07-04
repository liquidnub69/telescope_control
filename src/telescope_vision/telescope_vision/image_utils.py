import cv2


class ImageUtils:

    def grayscale(self, image):

        return cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY,
        )

    def blur(self, image):

        return cv2.GaussianBlur(
            image,
            (5, 5),
            0,
        )

    def threshold(self, image):

        _, binary = cv2.threshold(
            image,
            180,
            255,
            cv2.THRESH_BINARY,
        )

        return binary

    def show(
        self,
        title,
        image,
    ):

        cv2.imshow(
            title,
            image,
        )

        cv2.waitKey(0)