---
type: "Dataset"
title: "layer_amenaza_de_helada_x7yef"
description: "Capa vectorial infospie:layer_amenaza_de_helada_x7yef de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_amenaza_de_helada_x7yef"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_amenaza_de_helada_x7yef)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_helada_x7yef/metadata.json"
    title: "Metadatos de infospie:layer_amenaza_de_helada_x7yef en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_helada_x7yef/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_amenaza_de_helada_x7yef"
    alt_label:
      - "infospie:layer_amenaza_de_helada_x7yef"
      - "geodatosbolivia_minplanifica_infospie_layer_amenaza_de_helada_x7yef"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_amenaza_de_helada_x7yef/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7386097
      sha256: "5d34e3fa72e8f7a0421dec15018e632109dc7d646a23529e2953c02deebe8670"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_amenaza_de_helada_x7yef/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25917154
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_amenaza_de_helada_x7yef/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1846373
      sha256: "5456cfd1979474934656cf186d9d3a951a1c3dbb706dd2757d78bbac3772f036"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_helada_x7yef/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_helada_x7yef/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_helada_x7yef/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.061, -22.913, -57.533, -9.683]
---

# layer_amenaza_de_helada_x7yef

Capa vectorial infospie:layer_amenaza_de_helada_x7yef de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_amenaza_de_helada_x7yef`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_amenaza_de_helada_x7yef`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_amenaza_de_helada_x7yef)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1082
- **Extensión WGS84:** `[-70.061, -22.913, -57.533, -9.683]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_helada_x7yef/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_amenaza_de_helada_x7yef) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_amenaza_de_helada_x7yef`).
[^metadata]: Metadatos de infospie:layer_amenaza_de_helada_x7yef en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_helada_x7yef/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_helada_x7yef/datapackage.json`).
