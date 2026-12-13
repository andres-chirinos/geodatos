---
type: "Dataset"
title: "embargoed_areas_states"
description: "Capa vectorial mapbiomas-layers:embargoed_areas_states de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_embargoed_areas_states"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_embargoed_areas_states)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_embargoed_areas_states/metadata.json"
    title: "Metadatos de mapbiomas-layers:embargoed_areas_states en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_embargoed_areas_states/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "embargoed_areas_states"
    alt_label:
      - "mapbiomas-layers:embargoed_areas_states"
      - "geodatosbolivia_mapbiomas_mapbiomas_layers_embargoed_areas_states"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_embargoed_areas_states/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7065191
      sha256: "e0c266b8e6a620ed34da86f3b9973be30a8cb540b11b32704cc013718fc0084d"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_embargoed_areas_states/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48862095
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_embargoed_areas_states/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2891127
      sha256: "6aea5502f781f7093010b76a2ce2bb7bb06a18a7f58c18c86545088430276b75"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_embargoed_areas_states/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_embargoed_areas_states/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_embargoed_areas_states/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-61.8487, -32.4854, -37.3456, 0.4869]
---

# embargoed_areas_states

Capa vectorial mapbiomas-layers:embargoed_areas_states de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-layers:embargoed_areas_states`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_layers_embargoed_areas_states`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_embargoed_areas_states)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 37434
- **Extensión WGS84:** `[-61.8487, -32.4854, -37.3456, 0.4869]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_embargoed_areas_states/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_embargoed_areas_states) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_embargoed_areas_states`).
[^metadata]: Metadatos de mapbiomas-layers:embargoed_areas_states en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_embargoed_areas_states/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_embargoed_areas_states/datapackage.json`).
