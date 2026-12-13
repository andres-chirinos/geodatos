---
type: "Dataset"
title: "layer_vias_departamentales_montero_l2j1k"
description: "Capa vectorial infocapa:layer_vias_departamentales_montero_l2j1k de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_vias_departamentales_montero_l2j1k"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_vias_departamentales_montero_l2j1k)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vias_departamentales_montero_l2j1k/metadata.json"
    title: "Metadatos de infocapa:layer_vias_departamentales_montero_l2j1k en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vias_departamentales_montero_l2j1k/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_vias_departamentales_montero_l2j1k"
    alt_label:
      - "infocapa:layer_vias_departamentales_montero_l2j1k"
      - "geodatosbolivia_minplanifica_infocapa_layer_vias_departamentales_montero_l2j1k"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_vias_departamentales_montero_l2j1k/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7658
      sha256: "0fbf156268e45170e1935df520fc63cc66fb4b01a371434908b00ecc8c74d4d5"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_vias_departamentales_montero_l2j1k/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11463
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_vias_departamentales_montero_l2j1k/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24081
      sha256: "39b3f5ca3ec67a2e2845bb41657fb7a49621e943b1ad918078a3a35d3c212b08"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vias_departamentales_montero_l2j1k/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vias_departamentales_montero_l2j1k/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vias_departamentales_montero_l2j1k/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.320294, -17.389898, -63.163728, -17.254687]
---

# layer_vias_departamentales_montero_l2j1k

Capa vectorial infocapa:layer_vias_departamentales_montero_l2j1k de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_vias_departamentales_montero_l2j1k`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_vias_departamentales_montero_l2j1k`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_vias_departamentales_montero_l2j1k)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-63.320294, -17.389898, -63.163728, -17.254687]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vias_departamentales_montero_l2j1k/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_vias_departamentales_montero_l2j1k) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_vias_departamentales_montero_l2j1k`).
[^metadata]: Metadatos de infocapa:layer_vias_departamentales_montero_l2j1k en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vias_departamentales_montero_l2j1k/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vias_departamentales_montero_l2j1k/datapackage.json`).
