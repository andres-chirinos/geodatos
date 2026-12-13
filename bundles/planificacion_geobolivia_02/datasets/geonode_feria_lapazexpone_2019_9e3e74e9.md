---
type: "Dataset"
title: "Localización de la 5ta. Feria Internacional LA PAZ EXPONE 2019, Bolivia"
description: "Información geoespacial de la localización de la 5ta. Feria Internacional \"LAPAZ EXPONE 2019\", que se desarrolla en la Ciudad de La Paz en el Campo Ferial Chuquiago Marka en sus 3 bloques, ubicado en la zona de Bajo Següencoma avenida Costanera, del 4 al 14 de julio, reúne a más de 400 expositores…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_feria_lapazexpone_2019_9e3e74e9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_feria_lapazexpone_2019_9e3e74e9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_lapazexpone_2019_9e3e74e9/metadata.json"
    title: "Metadatos de geonode:feria_lapazexpone_2019_9e3e74e9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_lapazexpone_2019_9e3e74e9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de la 5ta. Feria Internacional LA PAZ EXPONE 2019, Bolivia"
    alt_label:
      - "geonode:feria_lapazexpone_2019_9e3e74e9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_feria_lapazexpone_2019_9e3e74e9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_feria_lapazexpone_2019_9e3e74e9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5221
      sha256: "344cebe13263ee94b39583568cb399963eee3e3d73bb260c9c2ff5cc2bf9545b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_feria_lapazexpone_2019_9e3e74e9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1441
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_feria_lapazexpone_2019_9e3e74e9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16777
      sha256: "2d68b6e25c5dc17f69b1cfafed0dbae20833747dfb04df904a76ca8d373648eb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_lapazexpone_2019_9e3e74e9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_lapazexpone_2019_9e3e74e9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_lapazexpone_2019_9e3e74e9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.097278, -16.53834, -68.095734, -16.535039]
---

# Localización de la 5ta. Feria Internacional LA PAZ EXPONE 2019, Bolivia

Información geoespacial de la localización de la 5ta. Feria Internacional "LAPAZ EXPONE 2019", que se desarrolla en la Ciudad de La Paz en el Campo Ferial Chuquiago Marka en sus 3 bloques, ubicado en la zona de Bajo Següencoma avenida Costanera, del 4 al 14 de julio, reúne a más de 400 expositores nacionales e internacionales, en los rubros de alimentos, construcción, servicios financieros, industria textil, turismo, hostelería, entre otros. La Paz Expone nace como una iniciativa del Gobierno en el marco de una alianza estratégica con la Federación de Empresarios Privados de La Paz. Información obtenida del Ministerio de Economía y Finanzas Públicas a julio 2019.

## Ficha técnica

- **Capa original:** `geonode:feria_lapazexpone_2019_9e3e74e9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_feria_lapazexpone_2019_9e3e74e9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_feria_lapazexpone_2019_9e3e74e9)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.097278, -16.53834, -68.095734, -16.535039]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_lapazexpone_2019_9e3e74e9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_feria_lapazexpone_2019_9e3e74e9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_feria_lapazexpone_2019_9e3e74e9`).
[^metadata]: Metadatos de geonode:feria_lapazexpone_2019_9e3e74e9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_lapazexpone_2019_9e3e74e9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_lapazexpone_2019_9e3e74e9/datapackage.json`).
