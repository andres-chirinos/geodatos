---
type: "Dataset"
title: "layer_deforestacion_2020_opo0r"
description: "Capa vectorial infocapa:layer_deforestacion_2020_opo0r de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2020_opo0r"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2020_opo0r)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2020_opo0r/metadata.json"
    title: "Metadatos de infocapa:layer_deforestacion_2020_opo0r en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2020_opo0r/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_deforestacion_2020_opo0r"
    alt_label:
      - "infocapa:layer_deforestacion_2020_opo0r"
      - "geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2020_opo0r"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2020_opo0r/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10842852
      sha256: "a9b9fe10ce67f7628794a6b710c2ee00fee60e5e45fdeb06a246db4896d6c181"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2020_opo0r/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 133529756
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2020_opo0r/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6378333
      sha256: "11f9eb40f0cd40fd8b01b3d21bb114763b0787ae501d46830187ca1f0ed9ce4a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2020_opo0r/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2020_opo0r/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2020_opo0r/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567602, -22.867155, -57.495592, -9.683479]
---

# layer_deforestacion_2020_opo0r

Capa vectorial infocapa:layer_deforestacion_2020_opo0r de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_deforestacion_2020_opo0r`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2020_opo0r`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2020_opo0r)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 207945
- **Extensión WGS84:** `[-69.567602, -22.867155, -57.495592, -9.683479]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2020_opo0r/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2020_opo0r) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2020_opo0r`).
[^metadata]: Metadatos de infocapa:layer_deforestacion_2020_opo0r en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2020_opo0r/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2020_opo0r/datapackage.json`).
