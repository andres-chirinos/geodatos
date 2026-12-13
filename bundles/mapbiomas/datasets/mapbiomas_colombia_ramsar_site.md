---
type: "Dataset"
title: "ramsar_site"
description: "Capa vectorial mapbiomas-colombia:ramsar_site de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_ramsar_site"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_ramsar_site)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_ramsar_site/metadata.json"
    title: "Metadatos de mapbiomas-colombia:ramsar_site en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_ramsar_site/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ramsar_site"
    alt_label:
      - "mapbiomas-colombia:ramsar_site"
      - "geodatosbolivia_mapbiomas_mapbiomas_colombia_ramsar_site"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_ramsar_site/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 393860
      sha256: "95e3e79e9d0f84d3f469124c7a2c0f3874bfd6a09b664d4082b24bfa3e818d74"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_ramsar_site/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2762166
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_ramsar_site/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 57937
      sha256: "8f6ceda1429cec145f85fd359028f598e3f9f443736bf25f623dd357ced4c101"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_ramsar_site/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_ramsar_site/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_ramsar_site/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-77.5312, -3.8745, -67.4927, 11.1059]
---

# ramsar_site

Capa vectorial mapbiomas-colombia:ramsar_site de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-colombia:ramsar_site`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_colombia_ramsar_site`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_ramsar_site)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-77.5312, -3.8745, -67.4927, 11.1059]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_ramsar_site/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_ramsar_site) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_ramsar_site`).
[^metadata]: Metadatos de mapbiomas-colombia:ramsar_site en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_ramsar_site/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_ramsar_site/datapackage.json`).
