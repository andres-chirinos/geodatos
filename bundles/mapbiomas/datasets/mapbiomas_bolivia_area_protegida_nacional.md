---
type: "Dataset"
title: "area-protegida-nacional"
description: "Capa vectorial mapbiomas-bolivia:area-protegida-nacional de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_nacional"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_nacional)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_area_protegida_nacional/metadata.json"
    title: "Metadatos de mapbiomas-bolivia:area-protegida-nacional en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_area_protegida_nacional/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "area-protegida-nacional"
    alt_label:
      - "mapbiomas-bolivia:area-protegida-nacional"
      - "geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_nacional"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_nacional/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 393282
      sha256: "8f64ca0845278234054bffcab4a911410fe72201d9e429b74ff4e1a5429fb2cb"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_nacional/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1685351
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_nacional/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 103864
      sha256: "1d9028f4e7824ee1fab6c717924d5e56b79cfaeb973856cca6e1d174059e8f4f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_area_protegida_nacional/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_area_protegida_nacional/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_area_protegida_nacional/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.3614, -22.8971, -57.4544, -11.2783]
---

# area-protegida-nacional

Capa vectorial mapbiomas-bolivia:area-protegida-nacional de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-bolivia:area-protegida-nacional`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_nacional`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_nacional)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 29
- **Extensión WGS84:** `[-69.3614, -22.8971, -57.4544, -11.2783]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_area_protegida_nacional/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_nacional) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_area_protegida_nacional`).
[^metadata]: Metadatos de mapbiomas-bolivia:area-protegida-nacional en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_area_protegida_nacional/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_area_protegida_nacional/datapackage.json`).
