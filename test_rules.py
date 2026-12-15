from rule import can_join_class


def test_member_with_membership_can_join():
    # Arrange
    age = 16
    has_membership = True
    # Act
    result = can_join_class(age, has_membership)
    # Assert
    assert result is True


def test_member_without_membership_cannot_join():
    # Arrange
    age = 16
    has_membership = False
    # Act
    result = can_join_class(age, has_membership)
    # Assert
    assert result is False