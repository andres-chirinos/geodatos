---
type: "Dataset"
title: "Mapa de temperaturas minimas anuales de Bolivia - SENAMHI 2014"
description: "Esta información presenta la distribución de temperaturas mínimas medias anuales en grados centígrados, brindando un panorama del comportamiento anual de temperaturas mínimas en nuestro país. Elaborado por el Servicio Nacional de Meteorologia e Hidrología (SENAMHI) con datos actualizados a mayo de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tmin_71_00"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tmin_71_00)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tmin_71_00/metadata.json"
    title: "Metadatos de geonode:tmin_71_00 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tmin_71_00/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de temperaturas minimas anuales de Bolivia - SENAMHI 2014"
    alt_label:
      - "geonode:tmin_71_00"
      - "geodatosbolivia_presidencia_geobolivia_geonode_tmin_71_00"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tmin_71_00/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 898746
      sha256: "8f58c5a575637980a32533117c5e3af4ff99d542fa3c20f5f29bc4e62527e1db"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tmin_71_00/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1901707
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tmin_71_00/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 166325
      sha256: "e2f4d773d656debf403dd619b6822728daaf6c44412ea8aa49618f3bed17a15b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tmin_71_00/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tmin_71_00/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tmin_71_00/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.5258, -22.9, -57.5054, -9.713754]
---

# Mapa de temperaturas minimas anuales de Bolivia - SENAMHI 2014

Esta información presenta la distribución de temperaturas mínimas medias anuales en grados centígrados, brindando un panorama del comportamiento anual de temperaturas mínimas en nuestro país. Elaborado por el Servicio Nacional de Meteorologia e Hidrología (SENAMHI) con datos actualizados a mayo de 2014.

## Ficha técnica

- **Capa original:** `geonode:tmin_71_00`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_tmin_71_00`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tmin_71_00)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 64
- **Extensión WGS84:** `[-69.5258, -22.9, -57.5054, -9.713754]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tmin_71_00/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tmin_71_00) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tmin_71_00`).
[^metadata]: Metadatos de geonode:tmin_71_00 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tmin_71_00/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tmin_71_00/datapackage.json`).
