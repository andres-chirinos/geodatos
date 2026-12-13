---
type: "Dataset"
title: "Localización geográfica de Tribunales Judiciales (2016)"
description: "Información geoespacial de la ubicación de Tribunales Judiciales a nivel nacional, se describe el nombre del recinto, la tipología, el departamento, dirección y teléfono . Elaborado por el Consejo de la Magistratura, con datos actualizados a abril de 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_magistratura_tribunales_032016_e893caa8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_magistratura_tribunales_032016_e893caa8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_tribunales_032016_e893caa8/metadata.json"
    title: "Metadatos de geonode:magistratura_tribunales_032016_e893caa8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_tribunales_032016_e893caa8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización geográfica de Tribunales Judiciales (2016)"
    alt_label:
      - "geonode:magistratura_tribunales_032016_e893caa8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_magistratura_tribunales_032016_e893caa8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_magistratura_tribunales_032016_e893caa8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7599
      sha256: "b195fd8f84fae43405a920c838ba3a8fed2f1f4d489dd0f645842373c51b7a70"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_magistratura_tribunales_032016_e893caa8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29476
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_magistratura_tribunales_032016_e893caa8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20699
      sha256: "54319eeaf7f70b495067adfc9bad4040d797bf8d5e37218f5775385a361d7282"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_tribunales_032016_e893caa8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_tribunales_032016_e893caa8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_tribunales_032016_e893caa8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.759801, -22.733507, -57.802162, -11.022039]
---

# Localización geográfica de Tribunales Judiciales (2016)

Información geoespacial de la ubicación de Tribunales Judiciales a nivel nacional, se describe el nombre del recinto, la tipología, el departamento, dirección y teléfono . Elaborado por el Consejo de la Magistratura, con datos actualizados a abril de 2016.

## Ficha técnica

- **Capa original:** `geonode:magistratura_tribunales_032016_e893caa8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_magistratura_tribunales_032016_e893caa8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_magistratura_tribunales_032016_e893caa8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 62
- **Extensión WGS84:** `[-68.759801, -22.733507, -57.802162, -11.022039]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_tribunales_032016_e893caa8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_magistratura_tribunales_032016_e893caa8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_magistratura_tribunales_032016_e893caa8`).
[^metadata]: Metadatos de geonode:magistratura_tribunales_032016_e893caa8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_tribunales_032016_e893caa8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_tribunales_032016_e893caa8/datapackage.json`).
