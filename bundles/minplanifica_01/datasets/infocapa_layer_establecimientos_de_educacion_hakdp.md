---
type: "Dataset"
title: "layer_establecimientos_de_educacion_hakdp"
description: "Capa vectorial infocapa:layer_establecimientos_de_educacion_hakdp de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_educacion_hakdp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_educacion_hakdp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_educacion_hakdp/metadata.json"
    title: "Metadatos de infocapa:layer_establecimientos_de_educacion_hakdp en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_educacion_hakdp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_establecimientos_de_educacion_hakdp"
    alt_label:
      - "infocapa:layer_establecimientos_de_educacion_hakdp"
      - "geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_educacion_hakdp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_educacion_hakdp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 813642
      sha256: "88ea1d5a96bf6cc09e383e3d0b8d26f4b4ab252cefcc93f89d04f74333bb4302"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_educacion_hakdp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6986056
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_educacion_hakdp/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 301982
      sha256: "34a97991f9255f2e160828468ed246d53d154f7a58ed0b58ed9bc8f95f0892a3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_educacion_hakdp/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_educacion_hakdp/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_educacion_hakdp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564774, -22.851732, -57.705265, -10.032903]
---

# layer_establecimientos_de_educacion_hakdp

Capa vectorial infocapa:layer_establecimientos_de_educacion_hakdp de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_establecimientos_de_educacion_hakdp`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_educacion_hakdp`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_educacion_hakdp)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15986
- **Extensión WGS84:** `[-69.564774, -22.851732, -57.705265, -10.032903]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_educacion_hakdp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_educacion_hakdp) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_educacion_hakdp`).
[^metadata]: Metadatos de infocapa:layer_establecimientos_de_educacion_hakdp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_educacion_hakdp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_educacion_hakdp/datapackage.json`).
