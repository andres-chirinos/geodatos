---
type: "Dataset"
title: "Categoría de las Plantas Industriales de Bolivia"
description: "El mapa muestra la distribución de las plantas industriales nacionales clasificada por sus diferentes categorías, según la matriz de seguimiento."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_categoria_de_las_plantas_industria_e3e2a50378ca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_categoria_de_las_plantas_industria_e3e2a50378ca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_categoria_de_las_plantas_industriales_de_bolivia_nfef4/metadata.json"
    title: "Metadatos de infospie:layer_categoria_de_las_plantas_industriales_de_bolivia_nfef4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_categoria_de_las_plantas_industriales_de_bolivia_nfef4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Categoría de las Plantas Industriales de Bolivia"
    alt_label:
      - "infospie:layer_categoria_de_las_plantas_industriales_de_bolivia_nfef4"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_categoria_de_las_plantas_industria_e3e2a50378ca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_categoria_de_las_plantas_industria_e3e2a50378ca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 30379
      sha256: "5e5e11e7f82fbb1c8b9626810b94b8dbeb4b3078a5cd819b0e820de202e5365d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_categoria_de_las_plantas_industria_e3e2a50378ca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 135372
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_categoria_de_las_plantas_industria_e3e2a50378ca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42347
      sha256: "77516e7362c2d98af3502c4655a3cbe02bba1d77585b68c9885e49c42d773144"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_categoria_de_las_plantas_industriales_de_bolivia_nfef4/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_categoria_de_las_plantas_industriales_de_bolivia_nfef4/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_categoria_de_las_plantas_industriales_de_bolivia_nfef4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.250556, -22.726516, -57.7155, -10.666]
---

# Categoría de las Plantas Industriales de Bolivia

El mapa muestra la distribución de las plantas industriales nacionales clasificada por sus diferentes categorías, según la matriz de seguimiento.

## Ficha técnica

- **Capa original:** `infospie:layer_categoria_de_las_plantas_industriales_de_bolivia_nfef4`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_categoria_de_las_plantas_industria_e3e2a50378ca`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_categoria_de_las_plantas_industria_e3e2a50378ca)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 172
- **Extensión WGS84:** `[-69.250556, -22.726516, -57.7155, -10.666]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_categoria_de_las_plantas_industriales_de_bolivia_nfef4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_categoria_de_las_plantas_industria_e3e2a50378ca) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_categoria_de_las_plantas_industria_e3e2a50378ca`).
[^metadata]: Metadatos de infospie:layer_categoria_de_las_plantas_industriales_de_bolivia_nfef4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_categoria_de_las_plantas_industriales_de_bolivia_nfef4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_categoria_de_las_plantas_industriales_de_bolivia_nfef4/datapackage.json`).
