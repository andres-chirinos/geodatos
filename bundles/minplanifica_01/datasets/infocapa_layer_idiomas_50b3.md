---
type: "Dataset"
title: "layer_idiomas_50b3"
description: "Capa vectorial infocapa:layer_idiomas_50b3 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_idiomas_50b3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_idiomas_50b3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_idiomas_50b3/metadata.json"
    title: "Metadatos de infocapa:layer_idiomas_50b3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_idiomas_50b3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_idiomas_50b3"
    alt_label:
      - "infocapa:layer_idiomas_50b3"
      - "geodatosbolivia_minplanifica_infocapa_layer_idiomas_50b3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_idiomas_50b3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3047
      sha256: "1afb6374897f4aba5d10d33542b0f33f6b30ce38364fdc4e2d4c99c69c626cb8"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_idiomas_50b3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2499
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_idiomas_50b3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19636
      sha256: "c503c345292bdd6f1801d0783d2620d9f6052a2b5583ea0cd7acb4209164398e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_idiomas_50b3/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_idiomas_50b3/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_idiomas_50b3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034063, -16.673269, -68.383547, -16.553084]
---

# layer_idiomas_50b3

Capa vectorial infocapa:layer_idiomas_50b3 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_idiomas_50b3`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_idiomas_50b3`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_idiomas_50b3)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-69.034063, -16.673269, -68.383547, -16.553084]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_idiomas_50b3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_idiomas_50b3) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_idiomas_50b3`).
[^metadata]: Metadatos de infocapa:layer_idiomas_50b3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_idiomas_50b3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_idiomas_50b3/datapackage.json`).
