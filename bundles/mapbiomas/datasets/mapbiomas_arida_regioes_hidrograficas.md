---
type: "Dataset"
title: "regioes_hidrograficas"
description: "Capa vectorial mapbiomas-arida:regioes_hidrograficas de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_regioes_hidrograficas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_regioes_hidrograficas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_regioes_hidrograficas/metadata.json"
    title: "Metadatos de mapbiomas-arida:regioes_hidrograficas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_regioes_hidrograficas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "regioes_hidrograficas"
    alt_label:
      - "mapbiomas-arida:regioes_hidrograficas"
      - "geodatosbolivia_mapbiomas_mapbiomas_arida_regioes_hidrograficas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_regioes_hidrograficas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 404627
      sha256: "5b85ab16da295ade1f29141346d246ec8057c9aeda60b02ab3782e451d790374"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_regioes_hidrograficas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1494863
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_regioes_hidrograficas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 158541
      sha256: "aeb11dcb487fc4432c5ebf2232a716a89df5bb0ea976408509e7f6b110c9ba28"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_regioes_hidrograficas/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_regioes_hidrograficas/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_regioes_hidrograficas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-55.9314, -26.8484, -34.7932, -0.499]
---

# regioes_hidrograficas

Capa vectorial mapbiomas-arida:regioes_hidrograficas de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-arida:regioes_hidrograficas`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_arida_regioes_hidrograficas`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_regioes_hidrograficas)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-55.9314, -26.8484, -34.7932, -0.499]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_regioes_hidrograficas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_regioes_hidrograficas) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_regioes_hidrograficas`).
[^metadata]: Metadatos de mapbiomas-arida:regioes_hidrograficas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_regioes_hidrograficas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_regioes_hidrograficas/datapackage.json`).
