---
type: "Dataset"
title: "layer_fisiografia_sx2zb"
description: "Capa vectorial infocapa:layer_fisiografia_sx2zb de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_fisiografia_sx2zb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_fisiografia_sx2zb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_sx2zb/metadata.json"
    title: "Metadatos de infocapa:layer_fisiografia_sx2zb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_sx2zb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_fisiografia_sx2zb"
    alt_label:
      - "infocapa:layer_fisiografia_sx2zb"
      - "geodatosbolivia_minplanifica_infocapa_layer_fisiografia_sx2zb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_fisiografia_sx2zb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15506753
      sha256: "f045e88ab72af2ad3667a26c362a9ff05e4e4865679720cf340cf0dff8c9b9ff"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_fisiografia_sx2zb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 55083641
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_fisiografia_sx2zb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5706489
      sha256: "a9ff4733bf5d24780237eb32e17cb3b942ecbf5da1b760b844b166d13a93f3af"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_sx2zb/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_sx2zb/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_sx2zb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.452092, -9.654608]
---

# layer_fisiografia_sx2zb

Capa vectorial infocapa:layer_fisiografia_sx2zb de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_fisiografia_sx2zb`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_fisiografia_sx2zb`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_fisiografia_sx2zb)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2705
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.452092, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_sx2zb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_fisiografia_sx2zb) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_fisiografia_sx2zb`).
[^metadata]: Metadatos de infocapa:layer_fisiografia_sx2zb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_sx2zb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_sx2zb/datapackage.json`).
