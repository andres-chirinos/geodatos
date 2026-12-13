---
type: "Dataset"
title: "Mapa de Establecimientos de Salud Bolivia_ 2016"
description: "Esta mapa muestra la distribución de establecimientos de salud en todo el territorio boliviano, de acuerdo al sistema de salud, la cobertura cuenta con información acerca de los diferentes tipos de establecimiento. Elaborado por el Ministerio de Salud con datos actualizados al año 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_establecimientosalud2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_establecimientosalud2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_establecimientosalud2016/metadata.json"
    title: "Metadatos de geonode:establecimientosalud2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_establecimientosalud2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Establecimientos de Salud Bolivia_ 2016"
    alt_label:
      - "geonode:establecimientosalud2016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_establecimientosalud2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_establecimientosalud2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 208848
      sha256: "2d3fbce6efbe4d1526d9696a1ae6b7653e99dd3701c9832d76a8071e1bc8242f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_establecimientosalud2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1375438
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_establecimientosalud2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 129565
      sha256: "caef4e75bbcf5a01de6a40e2d17ef5393f177373ea106e1e53d45efca013a2eb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_establecimientosalud2016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_establecimientosalud2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_establecimientosalud2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.569824, -22.852826, -57.71275, -10.015206]
---

# Mapa de Establecimientos de Salud Bolivia_ 2016

Esta mapa muestra la distribución de establecimientos de salud en todo el territorio boliviano, de acuerdo al sistema de salud, la cobertura cuenta con información acerca de los diferentes tipos de establecimiento. Elaborado por el Ministerio de Salud con datos actualizados al año 2016.

## Ficha técnica

- **Capa original:** `geonode:establecimientosalud2016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_establecimientosalud2016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_establecimientosalud2016)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3241
- **Extensión WGS84:** `[-69.569824, -22.852826, -57.71275, -10.015206]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_establecimientosalud2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_establecimientosalud2016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_establecimientosalud2016`).
[^metadata]: Metadatos de geonode:establecimientosalud2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_establecimientosalud2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_establecimientosalud2016/datapackage.json`).
