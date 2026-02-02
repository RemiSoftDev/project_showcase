

import 'package:equatable/equatable.dart';

/// Represents a core business item in the system.
/// Using Equatable for comparasion
class SingleItemEntity extends Equatable {
  final String id;
  final String title;
  final String description;
  final String category;
  final DateTime createdAt;
  final bool isActive;
  final double? rating;

  const SingleItemEntity({
    required this.id,
    required this.title,
    required this.description,
    required this.category,
    required this.createdAt,
    this.isActive = true,
    this.rating,
  });

  @override
  List<Object?> get props => [
        id,
        title,
        description,
        category,
        createdAt,
        isActive,
        rating,
      ];
}