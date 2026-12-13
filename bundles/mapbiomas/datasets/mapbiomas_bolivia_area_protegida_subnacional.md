---
type: "Dataset"
title: "area-protegida-subnacional"
description: "Capa vectorial mapbiomas-bolivia:area-protegida-subnacional de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_subnacional"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_subnacional)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_area_protegida_subnacional/metadata.json"
    title: "Metadatos de mapbiomas-bolivia:area-protegida-subnacional en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_area_protegida_subnacional/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "area-protegida-subnacional"
    alt_label:
      - "mapbiomas-bolivia:area-protegida-subnacional"
      - "geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_subnacional"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_subnacional/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 450250
      sha256: "7aa2b18f5f118e73b08f1db91223d37943125d0f18c2f328cef688cd86557f31"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_subnacional/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2370559
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_subnacional/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 113299
      sha256: "ea8c36698f417a4ad8d167d67fdaa0fb584220c9acbf6268743b4e365d072293"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_area_protegida_subnacional/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_area_protegida_subnacional/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_area_protegida_subnacional/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.2486, -21.9994, -58.3266, -9.6722]
---

# area-protegida-subnacional

Capa vectorial mapbiomas-bolivia:area-protegida-subnacional de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-bolivia:area-protegida-subnacional`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_subnacional`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_subnacional)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 124
- **Extensión WGS84:** `[-69.2486, -21.9994, -58.3266, -9.6722]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_area_protegida_subnacional/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_subnacional) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_subnacional`).
[^metadata]: Metadatos de mapbiomas-bolivia:area-protegida-subnacional en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_area_protegida_subnacional/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_area_protegida_subnacional/datapackage.json`).
