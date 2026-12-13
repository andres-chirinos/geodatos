---
type: "Dataset"
title: "Mapa de grado de amenazas antropicas en Bolivia_ 2002"
description: "Este mapa presenta la distribución geográfica de zonas según el grado de contaminación ambiental que generan los principales centros poblados, estos centros se localizan principalmente en las ciudades capitales departamentales y en los centros secundarios del país, siendo las fuentes principales de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amensoec"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amensoec)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amensoec/metadata.json"
    title: "Metadatos de geonode:amensoec en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amensoec/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de grado de amenazas antropicas en Bolivia_ 2002"
    alt_label:
      - "geonode:amensoec"
      - "geodatosbolivia_presidencia_geobolivia_geonode_amensoec"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amensoec/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 660305
      sha256: "2bead2e92ed0a9ca023c4be97cd3b9a08c6550fcf6a42507e44dce19a510a9c6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amensoec/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2180823
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amensoec/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 328961
      sha256: "a218e4053b527ef6f576496e28092aab3c03db2a20cde4c0f4d014f2b937a229"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amensoec/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amensoec/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amensoec/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.478587, -22.890759, -57.486783, -10.775922]
---

# Mapa de grado de amenazas antropicas en Bolivia_ 2002

Este mapa presenta la distribución geográfica de zonas según el grado de contaminación ambiental que generan los principales centros poblados, estos centros se localizan principalmente en las ciudades capitales departamentales y en los centros secundarios del país, siendo las fuentes principales de contaminación la industria, agroindustria, los desechos solidos y líquidos de las urbanizaciones así como también la contaminación atmosférica. Elaborado por el Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000

## Ficha técnica

- **Capa original:** `geonode:amensoec`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_amensoec`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amensoec)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3334
- **Extensión WGS84:** `[-69.478587, -22.890759, -57.486783, -10.775922]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amensoec/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amensoec) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amensoec`).
[^metadata]: Metadatos de geonode:amensoec en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amensoec/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amensoec/datapackage.json`).
