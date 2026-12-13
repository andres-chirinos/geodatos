---
type: "Dataset"
title: "Producción de Papa en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. Las zonas de producción con potencial productivo de este cultivo se distribuyen en 2 áreas, el área principal se ubica en el Altiplano Central y la segunda área se ubica en el Altiplano Norte…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2/metadata.json"
    title: "Metadatos de geonode:papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Papa en el Departamento de La Paz"
    alt_label:
      - "geonode:papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2"
      - "geodatosbolivia_planificacion_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1342868
      sha256: "325d72f7b40143dd116450ed7a2c7d3d5bd79d11ddccdb4e64356d355c05b668"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3644391
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 205024
      sha256: "b80f1beee97705b660eacde80751884b885e010c6bd433614fcb270a8c2a9c66"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.046856, -66.732113, -11.849681]
---

# Producción de Papa en el Departamento de La Paz

Las zonas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. Las zonas de producción con potencial productivo de este cultivo se distribuyen en 2 áreas, el área principal se ubica en el Altiplano Central y la segunda área se ubica en el Altiplano Norte, municipios ubicados al centro y sur de la zona, aunque en menor porcentaje.

## Ficha técnica

- **Capa original:** `geonode:papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 81
- **Extensión WGS84:** `[-69.468839, -18.046856, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2`).
[^metadata]: Metadatos de geonode:papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f_21e73ea2/datapackage.json`).
