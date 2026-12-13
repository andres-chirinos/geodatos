---
type: "Dataset"
title: "layer_xghj_nojgs"
description: "Capa vectorial infocapa:layer_xghj_nojgs de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_xghj_nojgs"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_xghj_nojgs)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_xghj_nojgs/metadata.json"
    title: "Metadatos de infocapa:layer_xghj_nojgs en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_xghj_nojgs/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_xghj_nojgs"
    alt_label:
      - "infocapa:layer_xghj_nojgs"
      - "geodatosbolivia_minplanifica_infocapa_layer_xghj_nojgs"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_xghj_nojgs/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2819951
      sha256: "e576bc286d6d37da5bd1a0abb569522d9fc78337ff1605087778f54a6a38e606"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_xghj_nojgs/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6784471
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_xghj_nojgs/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1329976
      sha256: "3e886a9ce83960291e2cd3767fe5ab2cf92020db50f6df616b78ef0f326e36b5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_xghj_nojgs/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_xghj_nojgs/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_xghj_nojgs/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.118479, -18.133215, -61.375133, -15.915103]
---

# layer_xghj_nojgs

Capa vectorial infocapa:layer_xghj_nojgs de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_xghj_nojgs`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_xghj_nojgs`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_xghj_nojgs)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 57
- **Extensión WGS84:** `[-64.118479, -18.133215, -61.375133, -15.915103]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_xghj_nojgs/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_xghj_nojgs) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_xghj_nojgs`).
[^metadata]: Metadatos de infocapa:layer_xghj_nojgs en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_xghj_nojgs/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_xghj_nojgs/datapackage.json`).
