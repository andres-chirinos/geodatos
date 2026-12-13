---
type: "Dataset"
title: "Establecimientos de salud de Bolivia_ 2012"
description: "Esta mapa muestra la distribución de establecimientos de salud en todo el territorio boliviano, de acuerdo al sistema de salud la cobertura cuenta con información acerca de centros de salud, centros de salud con camas, hospitales de segundo y tercer nivel, institutos especializados y puestos de sal…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_establecimientos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_establecimientos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_establecimientos/metadata.json"
    title: "Metadatos de geonode:establecimientos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_establecimientos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos de salud de Bolivia_ 2012"
    alt_label:
      - "geonode:establecimientos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_establecimientos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_establecimientos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 156872
      sha256: "5a80aa21500c4baa08911ebd5faa3e17b5fd9fdd732e1c83c616a414ffbfd4f4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_establecimientos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 945046
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_establecimientos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 81956
      sha256: "c6ec11d75adedfe447be15356ffce33432abfc39cdda598e99efb3919d5beb6e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_establecimientos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_establecimientos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_establecimientos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567, -22.845, -57.710361, -10.014602]
---

# Establecimientos de salud de Bolivia_ 2012

Esta mapa muestra la distribución de establecimientos de salud en todo el territorio boliviano, de acuerdo al sistema de salud la cobertura cuenta con información acerca de centros de salud, centros de salud con camas, hospitales de segundo y tercer nivel, institutos especializados y puestos de salud. Elaborado por el Ministerio de Salud y deportes con datos actualizados al año 2012.

## Ficha técnica

- **Capa original:** `geonode:establecimientos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_establecimientos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_establecimientos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2810
- **Extensión WGS84:** `[-69.567, -22.845, -57.710361, -10.014602]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_establecimientos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_establecimientos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_establecimientos`).
[^metadata]: Metadatos de geonode:establecimientos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_establecimientos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_establecimientos/datapackage.json`).
