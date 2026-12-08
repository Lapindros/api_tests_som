import allure
from market.tests.base import BaseTest


@allure.epic("Users")
@allure.feature("Wishlists")
class TestUsers(BaseTest):

    @allure.title("Get wishlist")
    def test_create_user(self):
        user = self.admin.users_api.create_user()
        self.admin.wishlist_api.get_wishlist_by_uuid(user.uuid)
