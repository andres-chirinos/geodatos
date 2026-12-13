---
type: "Dataset"
title: "EducacionSuperior"
description: "Capa vectorial sit:educacionsuperior de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_educacionsuperior"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_educacionsuperior)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionsuperior/metadata.json"
    title: "Metadatos de sit:educacionsuperior en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionsuperior/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "EducacionSuperior"
    alt_label:
      - "sit:educacionsuperior"
      - "geodatosbolivia_lapaz_sit_alt_sit_educacionsuperior"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_educacionsuperior/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8281
      sha256: "4c8121454dad65a21df06d93befbffb0929292b81887ebc74e779a421d0932f1"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_educacionsuperior/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23881
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_educacionsuperior/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20411
      sha256: "92a81276f5808cb1ce1e3fff3bca6973baf6d8d246fda3f449734c4c616789cf"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionsuperior/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionsuperior/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionsuperior/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.156102, -16.540746, -68.066358, -16.475343]
---

# EducacionSuperior

Capa vectorial sit:educacionsuperior de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:educacionsuperior`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_educacionsuperior`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_educacionsuperior)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 60
- **Extensión WGS84:** `[-68.156102, -16.540746, -68.066358, -16.475343]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionsuperior/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_educacionsuperior) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_educacionsuperior`).
[^metadata]: Metadatos de sit:educacionsuperior en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionsuperior/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionsuperior/datapackage.json`).
