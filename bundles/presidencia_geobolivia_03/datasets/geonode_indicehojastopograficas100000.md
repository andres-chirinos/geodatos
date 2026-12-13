---
type: "Dataset"
title: "Mapa indice de hojas topograficas escala 1:100000 - IGM"
description: "Cobertura de hojas topográficas del territorio nacional, elaborado en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia, en base a la distribución de hojas topográficas generadas a escala 1:100000 en el año 2003."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas100000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas100000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas100000/metadata.json"
    title: "Metadatos de geonode:indicehojastopograficas100000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas100000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa indice de hojas topograficas escala 1:100000 - IGM"
    alt_label:
      - "geonode:indicehojastopograficas100000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas100000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas100000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32044
      sha256: "220dc3c449dc37d74157249e6843d9ecdd2e4b238491ea214b5c9da954135e42"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas100000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 229337
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas100000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 55949
      sha256: "5dd907144cc415464e244ec6f3aa238aa916423dad4aff6ceda6ccb11007c75d"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas100000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas100000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas100000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.99998, -23.000004, -57.000024, -9.50005]
---

# Mapa indice de hojas topograficas escala 1:100000 - IGM

Cobertura de hojas topográficas del territorio nacional,   elaborado en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia, en base a la distribución de hojas topográficas generadas a escala 1:100000 en el año 2003.

## Ficha técnica

- **Capa original:** `geonode:indicehojastopograficas100000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas100000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas100000)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 436
- **Extensión WGS84:** `[-69.99998, -23.000004, -57.000024, -9.50005]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas100000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas100000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas100000`).
[^metadata]: Metadatos de geonode:indicehojastopograficas100000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas100000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas100000/datapackage.json`).
