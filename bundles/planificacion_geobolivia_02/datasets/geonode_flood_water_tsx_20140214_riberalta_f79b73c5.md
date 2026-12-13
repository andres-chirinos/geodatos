---
type: "Dataset"
title: "Inundaciones en Riberalta, Departamento de Beni, Bolivia Febrero (2014)"
description: "Información geoespacial de las áreas inundadas detectadas por satélite en los alrededores de la ciudad de Riberalta, en el departamento de Beni, Bolivia, usando datos de TerraSAR-X obtenidos el 13 de Febrero de 2014. Las signaturas de agua han sido detectadas principalmente en los alrededores de la…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_flood_water_tsx_20140214_riberalta_f79b73c5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_flood_water_tsx_20140214_riberalta_f79b73c5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flood_water_tsx_20140214_riberalta_f79b73c5/metadata.json"
    title: "Metadatos de geonode:flood_water_tsx_20140214_riberalta_f79b73c5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flood_water_tsx_20140214_riberalta_f79b73c5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Inundaciones en Riberalta, Departamento de Beni, Bolivia Febrero (2014)"
    alt_label:
      - "geonode:flood_water_tsx_20140214_riberalta_f79b73c5"
      - "geodatosbolivia_planificacion_geobolivia_geonode_flood_water_tsx_20140214_riberalta_f79b73c5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_flood_water_tsx_20140214_riberalta_f79b73c5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5952630
      sha256: "af7b2e59ab05b1586a693cb85bf6cebb5d6db25fe371ba43330cf6af0543cfff"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_flood_water_tsx_20140214_riberalta_f79b73c5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15631532
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_flood_water_tsx_20140214_riberalta_f79b73c5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 528738
      sha256: "9b923f9fba2f5ed3f5b0904efbce65199bf988807e22ff94175c69fb07e85cca"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flood_water_tsx_20140214_riberalta_f79b73c5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flood_water_tsx_20140214_riberalta_f79b73c5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flood_water_tsx_20140214_riberalta_f79b73c5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.155721, -11.063077, -66.041495, -10.951506]
---

# Inundaciones en Riberalta, Departamento de Beni, Bolivia Febrero (2014)

Información geoespacial de las áreas inundadas detectadas por satélite en los alrededores de la ciudad de Riberalta, en el departamento de Beni, Bolivia, usando datos de TerraSAR-X obtenidos el 13 de Febrero de 2014. Las signaturas de agua han sido detectadas principalmente en los alrededores de la ciudad, no habiéndose observado masas de agua en el interior de la misma. Es probable que la extensión de las inundaciones haya sido infra estimada a lo largo de las zonas construidas, dadas las especiales características de la imagen de satélite utilizada. Este es un análisis preliminar que aún no ha sido validado en el terreno, elaborado por UNITAR /UNOSAT, instituto de entrenamiento e investigación de la Organización de Naciones Unidas.

## Ficha técnica

- **Capa original:** `geonode:flood_water_tsx_20140214_riberalta_f79b73c5`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_flood_water_tsx_20140214_riberalta_f79b73c5`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_flood_water_tsx_20140214_riberalta_f79b73c5)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2607
- **Extensión WGS84:** `[-66.155721, -11.063077, -66.041495, -10.951506]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flood_water_tsx_20140214_riberalta_f79b73c5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_flood_water_tsx_20140214_riberalta_f79b73c5) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_flood_water_tsx_20140214_riberalta_f79b73c5`).
[^metadata]: Metadatos de geonode:flood_water_tsx_20140214_riberalta_f79b73c5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flood_water_tsx_20140214_riberalta_f79b73c5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flood_water_tsx_20140214_riberalta_f79b73c5/datapackage.json`).
