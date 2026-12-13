---
type: "Dataset"
title: "Mapa Disposición de Residuos Sólidos de la Región Metropolitana del Departamento de La Paz, Bolivia 2017"
description: "El mapa muestra la ubicación de los botaderos a cielo abierto, relleno sanitario y los que no cuentan con sitios de disposición final de residuos sólidos ubicados en la Región Metropolitana del Departamento de La Paz, sólo los municipios de La Paz y El Alto tienen rellenos sanitarios, los cuales co…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_disposicion_residuos_lpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_disposicion_residuos_lpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_disposicion_residuos_lpz/metadata.json"
    title: "Metadatos de geonode:metropoli_disposicion_residuos_lpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_disposicion_residuos_lpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Disposición de Residuos Sólidos de la Región Metropolitana del Departamento de La Paz, Bolivia 2017"
    alt_label:
      - "geonode:metropoli_disposicion_residuos_lpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_metropoli_disposicion_residuos_lpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_disposicion_residuos_lpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5702
      sha256: "17253f861d18d0b9bda945aa765df86f35f0106d0c477ab67a787b9f72fff5e9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_disposicion_residuos_lpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4747
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_disposicion_residuos_lpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21302
      sha256: "222da3ed35ec8c37ac39b913484b1c81d9233ec16cbd628499d55b9b679ef2aa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_disposicion_residuos_lpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_disposicion_residuos_lpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_disposicion_residuos_lpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.474211, -16.667449, -68.017279, -16.415262]
---

# Mapa Disposición de Residuos Sólidos de la Región Metropolitana del Departamento de La Paz, Bolivia 2017

El mapa muestra la ubicación de los botaderos a cielo abierto, relleno sanitario y los que no cuentan con sitios de disposición final de residuos sólidos ubicados en la Región Metropolitana del Departamento de La Paz, sólo los municipios de La Paz y El Alto tienen rellenos sanitarios, los cuales coadyuvan a la prevención y control de la contaminación ambiental a través de geomembranas, sistemas de captación y tratamiento para lixiviados y gases y pozos de monitoreo de aguas subterráneas entre los principales.  Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_disposicion_residuos_lpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_metropoli_disposicion_residuos_lpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_disposicion_residuos_lpz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-68.474211, -16.667449, -68.017279, -16.415262]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_disposicion_residuos_lpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_disposicion_residuos_lpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_disposicion_residuos_lpz`).
[^metadata]: Metadatos de geonode:metropoli_disposicion_residuos_lpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_disposicion_residuos_lpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_disposicion_residuos_lpz/datapackage.json`).
