---
type: "Dataset"
title: "layer_fghjkln_lkn4j"
description: "Capa vectorial infocapa:layer_fghjkln_lkn4j de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_fghjkln_lkn4j"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_fghjkln_lkn4j)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fghjkln_lkn4j/metadata.json"
    title: "Metadatos de infocapa:layer_fghjkln_lkn4j en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fghjkln_lkn4j/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_fghjkln_lkn4j"
    alt_label:
      - "infocapa:layer_fghjkln_lkn4j"
      - "geodatosbolivia_minplanifica_infocapa_layer_fghjkln_lkn4j"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_fghjkln_lkn4j/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2179151
      sha256: "7a84c875c8c8d56b8ec4ed43e03b763b062114218ce47e3d1f001d80392acc2e"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_fghjkln_lkn4j/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8981942
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_fghjkln_lkn4j/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 126960
      sha256: "8aa6f27632297dcfbc47bd81a2f78a7a8cae853b696cb99891229a02e8b57b58"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fghjkln_lkn4j/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fghjkln_lkn4j/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fghjkln_lkn4j/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.324384, -22.044626, -57.816934, -16.306835]
---

# layer_fghjkln_lkn4j

Capa vectorial infocapa:layer_fghjkln_lkn4j de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_fghjkln_lkn4j`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_fghjkln_lkn4j`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_fghjkln_lkn4j)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 457
- **Extensión WGS84:** `[-70.324384, -22.044626, -57.816934, -16.306835]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fghjkln_lkn4j/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_fghjkln_lkn4j) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_fghjkln_lkn4j`).
[^metadata]: Metadatos de infocapa:layer_fghjkln_lkn4j en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fghjkln_lkn4j/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fghjkln_lkn4j/datapackage.json`).
