---
type: "Dataset"
title: "ecoregions"
description: "Capa vectorial mapbiomas-uruguay:ecoregions de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_uruguay_ecoregions"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_uruguay_ecoregions)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_ecoregions/metadata.json"
    title: "Metadatos de mapbiomas-uruguay:ecoregions en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_ecoregions/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ecoregions"
    alt_label:
      - "mapbiomas-uruguay:ecoregions"
      - "geodatosbolivia_mapbiomas_mapbiomas_uruguay_ecoregions"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_uruguay_ecoregions/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1049233
      sha256: "d29a12d1fd8c7bad30453bd37b4307aad25623ea95aba8e4a9ef39196c10ab97"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_uruguay_ecoregions/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5070725
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_uruguay_ecoregions/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 641973
      sha256: "e26414457624b67485321e7605447b84ca640ebf0622a78c2e235cc2450f275a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_ecoregions/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_ecoregions/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_ecoregions/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-58.4947, -34.9739, -53.0757, -30.0856]
---

# ecoregions

Capa vectorial mapbiomas-uruguay:ecoregions de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-uruguay:ecoregions`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_uruguay_ecoregions`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_uruguay_ecoregions)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-58.4947, -34.9739, -53.0757, -30.0856]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_ecoregions/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_uruguay_ecoregions) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_uruguay_ecoregions`).
[^metadata]: Metadatos de mapbiomas-uruguay:ecoregions en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_ecoregions/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_ecoregions/datapackage.json`).
