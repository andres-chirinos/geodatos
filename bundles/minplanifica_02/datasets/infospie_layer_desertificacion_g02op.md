---
type: "Dataset"
title: "layer_desertificacion_g02op"
description: "Capa vectorial infospie:layer_desertificacion_g02op de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_desertificacion_g02op"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_desertificacion_g02op)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_desertificacion_g02op/metadata.json"
    title: "Metadatos de infospie:layer_desertificacion_g02op en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_desertificacion_g02op/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_desertificacion_g02op"
    alt_label:
      - "infospie:layer_desertificacion_g02op"
      - "geodatosbolivia_minplanifica_infospie_layer_desertificacion_g02op"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_desertificacion_g02op/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4711117
      sha256: "b1839febbc826fed5638897f6565bb551869d2a059fc041b4fcefb44abc5fd46"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_desertificacion_g02op/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16235199
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_desertificacion_g02op/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 892502
      sha256: "a9bdc374f067c6442c6b0b70b839dddddc679979fed8238bffbb6aca3549a612"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_desertificacion_g02op/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_desertificacion_g02op/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_desertificacion_g02op/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.040303, -22.91797, -57.697823, -14.236492]
---

# layer_desertificacion_g02op

Capa vectorial infospie:layer_desertificacion_g02op de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_desertificacion_g02op`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_desertificacion_g02op`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_desertificacion_g02op)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 557
- **Extensión WGS84:** `[-70.040303, -22.91797, -57.697823, -14.236492]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_desertificacion_g02op/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_desertificacion_g02op) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_desertificacion_g02op`).
[^metadata]: Metadatos de infospie:layer_desertificacion_g02op en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_desertificacion_g02op/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_desertificacion_g02op/datapackage.json`).
