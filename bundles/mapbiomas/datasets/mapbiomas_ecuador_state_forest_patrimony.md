---
type: "Dataset"
title: "state_forest_patrimony"
description: "Capa vectorial mapbiomas-ecuador:state_forest_patrimony de MapBiomas archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mapbiomas"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_state_forest_patrimony"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_state_forest_patrimony)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_state_forest_patrimony/metadata.json"
    title: "Metadatos de mapbiomas-ecuador:state_forest_patrimony en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_state_forest_patrimony/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "state_forest_patrimony"
    alt_label:
      - "mapbiomas-ecuador:state_forest_patrimony"
      - "geodatosbolivia_mapbiomas_mapbiomas_ecuador_state_forest_patrimony"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_state_forest_patrimony/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 138051
      sha256: "62bd90efe665f74760eaa4b699c89d74cad03ec04ba4b9451481add2a8201092"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_state_forest_patrimony/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 522277
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_state_forest_patrimony/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52157
      sha256: "56ada2d03802862ee9b93d1451b5f59805ee2334b65910d7a5cb64588e3ab628"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mapbiomas.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_state_forest_patrimony/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_state_forest_patrimony/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_state_forest_patrimony/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-80.0828, -3.0293, -75.2372, 1.3251]
---

# state_forest_patrimony

Capa vectorial mapbiomas-ecuador:state_forest_patrimony de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-ecuador:state_forest_patrimony`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_ecuador_state_forest_patrimony`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_state_forest_patrimony)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-80.0828, -3.0293, -75.2372, 1.3251]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_state_forest_patrimony/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_state_forest_patrimony) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_state_forest_patrimony`).
[^metadata]: Metadatos de mapbiomas-ecuador:state_forest_patrimony en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_state_forest_patrimony/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_state_forest_patrimony/datapackage.json`).
