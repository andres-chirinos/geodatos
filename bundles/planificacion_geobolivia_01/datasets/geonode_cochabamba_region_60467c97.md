---
type: "Dataset"
title: "Regiones del Departamento de Cochabamba, Bolivia (2018)"
description: "Información geoespacial de las 5 regiones del departamento de Cochabamba, que son: Metropolitana, Valles, Trópico, Cono Sur y Andina, conformado por 47 Gobiernos Municipales, Estas regiones geográficas presentan características específicas; en cultura, economía, relieve, clima, política y factores…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cochabamba_region_60467c97"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cochabamba_region_60467c97)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cochabamba_region_60467c97/metadata.json"
    title: "Metadatos de geonode:cochabamba_region_60467c97 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cochabamba_region_60467c97/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Regiones del Departamento de Cochabamba, Bolivia (2018)"
    alt_label:
      - "geonode:cochabamba_region_60467c97"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cochabamba_region_60467c97"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cochabamba_region_60467c97/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 303947
      sha256: "e6977e01d51338a9b8d06e1b5ee2bfddd3cff65d33e32f5a93ddf396c0ac6c28"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cochabamba_region_60467c97/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 764113
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cochabamba_region_60467c97/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 86617
      sha256: "1627ede9f42337aa10e5f6958253d18748f09f3c738842178d469400bbfb1e13"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cochabamba_region_60467c97/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cochabamba_region_60467c97/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cochabamba_region_60467c97/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.005742, -18.681806, -64.234106, -15.779917]
---

# Regiones del Departamento de Cochabamba, Bolivia (2018)

Información geoespacial de las 5 regiones del departamento de Cochabamba, que son: Metropolitana, Valles, Trópico, Cono Sur y Andina, conformado por 47 Gobiernos Municipales, Estas regiones geográficas presentan características específicas; en cultura, economía, relieve, clima, política y factores ambientales con sus diferentes especies de flora y fauna. Información obtenida de la Asociación de Gobiernos Autónomos Municipales de Cochabamba (AMDECO) a julio 2018.

## Ficha técnica

- **Capa original:** `geonode:cochabamba_region_60467c97`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cochabamba_region_60467c97`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cochabamba_region_60467c97)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-67.005742, -18.681806, -64.234106, -15.779917]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cochabamba_region_60467c97/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cochabamba_region_60467c97) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cochabamba_region_60467c97`).
[^metadata]: Metadatos de geonode:cochabamba_region_60467c97 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cochabamba_region_60467c97/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cochabamba_region_60467c97/datapackage.json`).
