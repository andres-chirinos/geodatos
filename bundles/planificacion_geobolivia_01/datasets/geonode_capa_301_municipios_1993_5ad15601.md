---
type: "Dataset"
title: "Plantilla para visualización de los 301 municipios de Bolivia el año (1993)"
description: "La presente plantilla trata de mostrar los 301 polígonos que conforman los municipios, la información base fue del Ministerio de Autonomías del año 1993."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_capa_301_municipios_1993_5ad15601"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_capa_301_municipios_1993_5ad15601)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_301_municipios_1993_5ad15601/metadata.json"
    title: "Metadatos de geonode:capa_301_municipios_1993_5ad15601 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_301_municipios_1993_5ad15601/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantilla para visualización de los 301 municipios de Bolivia el año (1993)"
    alt_label:
      - "geonode:capa_301_municipios_1993_5ad15601"
      - "geodatosbolivia_planificacion_geobolivia_geonode_capa_301_municipios_1993_5ad15601"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_capa_301_municipios_1993_5ad15601/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7541236
      sha256: "8bec82f140f8be4cc0dbb19c39f305b1a925abbcd2c613b6ffacdc208b521342"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_capa_301_municipios_1993_5ad15601/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24167913
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_capa_301_municipios_1993_5ad15601/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1949826
      sha256: "2af3f372150f1aa2eabee9dd5d254b948fb47acc36fb5e549586a783bcbc5c77"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_301_municipios_1993_5ad15601/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_301_municipios_1993_5ad15601/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_301_municipios_1993_5ad15601/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643758, -22.903359, -57.453443, -9.666254]
---

# Plantilla para visualización de los 301 municipios de Bolivia el año (1993)

La presente plantilla trata de mostrar los 301 polígonos que conforman los municipios, la información base fue del Ministerio de Autonomías del año 1993.

## Ficha técnica

- **Capa original:** `geonode:capa_301_municipios_1993_5ad15601`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_capa_301_municipios_1993_5ad15601`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_capa_301_municipios_1993_5ad15601)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 301
- **Extensión WGS84:** `[-69.643758, -22.903359, -57.453443, -9.666254]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_301_municipios_1993_5ad15601/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_capa_301_municipios_1993_5ad15601) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_capa_301_municipios_1993_5ad15601`).
[^metadata]: Metadatos de geonode:capa_301_municipios_1993_5ad15601 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_301_municipios_1993_5ad15601/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_301_municipios_1993_5ad15601/datapackage.json`).
