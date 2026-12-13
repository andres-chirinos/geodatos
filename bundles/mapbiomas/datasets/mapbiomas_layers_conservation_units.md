---
type: "Dataset"
title: "conservation_units"
description: "Capa vectorial mapbiomas-layers:conservation_units de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_conservation_units"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_conservation_units)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_conservation_units/metadata.json"
    title: "Metadatos de mapbiomas-layers:conservation_units en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_conservation_units/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "conservation_units"
    alt_label:
      - "mapbiomas-layers:conservation_units"
      - "geodatosbolivia_mapbiomas_mapbiomas_layers_conservation_units"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_conservation_units/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12694496
      sha256: "870dfafc35a5e884fffc36af742845dd0c64f07c02c69e7268bb28fe55c42674"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_conservation_units/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 64224435
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_conservation_units/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4032131
      sha256: "ffb9720646b2adbe07e6151f6dfd4f1da376bc0910e56c2089d407c076e37f37"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_conservation_units/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_conservation_units/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_conservation_units/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.9912, -32.9303, -25.2909, 5.2719]
---

# conservation_units

Capa vectorial mapbiomas-layers:conservation_units de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-layers:conservation_units`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_layers_conservation_units`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_conservation_units)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 2739
- **Extensión WGS84:** `[-73.9912, -32.9303, -25.2909, 5.2719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_conservation_units/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_conservation_units) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_conservation_units`).
[^metadata]: Metadatos de mapbiomas-layers:conservation_units en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_conservation_units/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_conservation_units/datapackage.json`).
