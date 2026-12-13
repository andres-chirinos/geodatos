---
type: "Dataset"
title: "Localización de Direcciones Departamentales de educación Bolivia (2017)"
description: "Información geoespacial de la localización de los 9 Edificios de Direcciones Departamentales de Educación en Bolivia, donde funcionan las Direcciones Departamentales de Educación en cada Departamento."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_departamental_educacion2017_e3d88855"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_departamental_educacion2017_e3d88855)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamental_educacion2017_e3d88855/metadata.json"
    title: "Metadatos de geonode:departamental_educacion2017_e3d88855 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamental_educacion2017_e3d88855/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Direcciones Departamentales de educación Bolivia (2017)"
    alt_label:
      - "geonode:departamental_educacion2017_e3d88855"
      - "geodatosbolivia_planificacion_geobolivia_geonode_departamental_educacion2017_e3d88855"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_departamental_educacion2017_e3d88855/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3091
      sha256: "a82b71df039b79a722ecbfff7b28931f43476c4511acefee4598d2811c9c6079"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_departamental_educacion2017_e3d88855/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2690
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_departamental_educacion2017_e3d88855/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19383
      sha256: "d4723127084e8b818f10a7e78aa41d246ef0dfd503760d124d5939a44e842593"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamental_educacion2017_e3d88855/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamental_educacion2017_e3d88855/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamental_educacion2017_e3d88855/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.75762, -21.538705, -63.178016, -11.022897]
---

# Localización de Direcciones Departamentales de educación Bolivia (2017)

Información geoespacial de la localización de los 9 Edificios de Direcciones Departamentales de Educación en Bolivia, donde funcionan las Direcciones Departamentales de Educación en cada Departamento.

## Ficha técnica

- **Capa original:** `geonode:departamental_educacion2017_e3d88855`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_departamental_educacion2017_e3d88855`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_departamental_educacion2017_e3d88855)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.75762, -21.538705, -63.178016, -11.022897]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamental_educacion2017_e3d88855/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_departamental_educacion2017_e3d88855) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_departamental_educacion2017_e3d88855`).
[^metadata]: Metadatos de geonode:departamental_educacion2017_e3d88855 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamental_educacion2017_e3d88855/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamental_educacion2017_e3d88855/datapackage.json`).
