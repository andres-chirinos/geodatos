---
type: "Dataset"
title: "layer_asdfhng_xs53a"
description: "Capa vectorial infocapa:layer_asdfhng_xs53a de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "minplanifica"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_asdfhng_xs53a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_asdfhng_xs53a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_asdfhng_xs53a/metadata.json"
    title: "Metadatos de infocapa:layer_asdfhng_xs53a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_asdfhng_xs53a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_asdfhng_xs53a"
    alt_label:
      - "infocapa:layer_asdfhng_xs53a"
      - "geodatosbolivia_minplanifica_infocapa_layer_asdfhng_xs53a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_asdfhng_xs53a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 920791
      sha256: "e6595be45065640d75c03dbb346f5a1e20e58bfe4e241e3737e5f733b469f187"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_asdfhng_xs53a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2821467
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_asdfhng_xs53a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 155473
      sha256: "177e98b5686557c7f8ecaa33c4125e82c15e89f7dfe2934c981657bd9af92ba1"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/minplanifica.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_asdfhng_xs53a/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_asdfhng_xs53a/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_asdfhng_xs53a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.06731, -22.630181, -60.639638, -11.851743]
---

# layer_asdfhng_xs53a

Capa vectorial infocapa:layer_asdfhng_xs53a de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_asdfhng_xs53a`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_asdfhng_xs53a`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_asdfhng_xs53a)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 112
- **Extensión WGS84:** `[-69.06731, -22.630181, -60.639638, -11.851743]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_asdfhng_xs53a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_asdfhng_xs53a) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_asdfhng_xs53a`).
[^metadata]: Metadatos de infocapa:layer_asdfhng_xs53a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_asdfhng_xs53a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_asdfhng_xs53a/datapackage.json`).
