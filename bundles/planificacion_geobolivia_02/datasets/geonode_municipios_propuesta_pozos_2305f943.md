---
type: "Dataset"
title: "Municipios Propuestos Instalación Pozos, Bolivia (2020)"
description: "Información geoespacial de los municipios propuestos para la instalación de pozos, de acuerdo a la recurrencia y nivel de riesgo de sequia se proponen los siguientes municipios para la implementación de pozos de agua. Información obtenida del Viceministerio de Defensa Civil en fecha 29 de agosto de…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_propuesta_pozos_2305f943"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_propuesta_pozos_2305f943)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_propuesta_pozos_2305f943/metadata.json"
    title: "Metadatos de geonode:municipios_propuesta_pozos_2305f943 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_propuesta_pozos_2305f943/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios Propuestos Instalación Pozos, Bolivia (2020)"
    alt_label:
      - "geonode:municipios_propuesta_pozos_2305f943"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_propuesta_pozos_2305f943"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_propuesta_pozos_2305f943/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 432208
      sha256: "c3223405d8c439ed83291be6ad72becdd6d5d52e0d28812c72e4bd6da140002d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_propuesta_pozos_2305f943/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 926769
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_propuesta_pozos_2305f943/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48439
      sha256: "b0ded76b3710115a17f4886fb423a36dcd8323692757e7e8e814bcb6883d14fd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_propuesta_pozos_2305f943/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_propuesta_pozos_2305f943/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_propuesta_pozos_2305f943/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.515781, -22.251404, -62.260919, -12.000007]
---

# Municipios Propuestos Instalación Pozos, Bolivia (2020)

Información geoespacial de los municipios propuestos para la instalación de pozos, de acuerdo a la recurrencia y nivel de riesgo de sequia se proponen los siguientes municipios para la implementación de pozos de agua. Información obtenida del Viceministerio de Defensa Civil en fecha 29 de agosto del 2020.

## Ficha técnica

- **Capa original:** `geonode:municipios_propuesta_pozos_2305f943`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_propuesta_pozos_2305f943`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_propuesta_pozos_2305f943)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-66.515781, -22.251404, -62.260919, -12.000007]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_propuesta_pozos_2305f943/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_propuesta_pozos_2305f943) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_propuesta_pozos_2305f943`).
[^metadata]: Metadatos de geonode:municipios_propuesta_pozos_2305f943 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_propuesta_pozos_2305f943/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_propuesta_pozos_2305f943/datapackage.json`).
