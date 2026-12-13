---
type: "Dataset"
title: "Cuencas principales Direccion Nacional de Cuencas Hidrograficas - Plan Nacional de Manejo de Cuencas Hidrograficas en Bolivia (PLAMACH-BOL)"
description: "Bolivia, desde el punto de vista hidrográfico, cuenta con tres grandes cuencas hidrográficas, denominadas del Amazonas, del Plata y Cerrada o del Altiplano, además de la vertiente del Pacífico, mucho menor pero de mucha importancia económica."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuencas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cuencas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas/metadata.json"
    title: "Metadatos de geonode:cuencas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas principales Direccion Nacional de Cuencas Hidrograficas - Plan Nacional de Manejo de Cuencas Hidrograficas en Bolivia (PLAMACH-BOL)"
    alt_label:
      - "geonode:cuencas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cuencas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuencas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 244766
      sha256: "a58b5e1e167e33cbb2da172a14545732792a6036b24b5107e75ddad4ad970204"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuencas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 479036
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuencas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 72543
      sha256: "c26e438b97ec2e4ccb6f7b73c26197424a839bb14ac31fff9ad2b77677d3ac51"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640125, -22.902296, -57.465709, -9.656503]
---

# Cuencas principales Direccion Nacional de Cuencas Hidrograficas - Plan Nacional de Manejo de Cuencas Hidrograficas en Bolivia (PLAMACH-BOL)

Bolivia, desde el punto de vista hidrográfico, cuenta con tres grandes cuencas hidrográficas, denominadas del Amazonas, del Plata y Cerrada o del Altiplano, además de la vertiente del Pacífico, mucho menor pero de mucha importancia económica.

## Ficha técnica

- **Capa original:** `geonode:cuencas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cuencas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuencas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-69.640125, -22.902296, -57.465709, -9.656503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cuencas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuencas`).
[^metadata]: Metadatos de geonode:cuencas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas/datapackage.json`).
