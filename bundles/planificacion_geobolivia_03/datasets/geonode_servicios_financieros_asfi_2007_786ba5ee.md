---
type: "Dataset"
title: "Cobertura de Servicios Financieros por Municipio a Diciembre 2007, Bolivia"
description: "Cobertura de servicios financieros por municipio en el territorio nacional hasta diciembre del año 2007, donde se observa 79 municipios con cobertura financiera (color verde) y 260 con nula cobertura financiera, la cobertura financiera en ese tiempo alcanzaba al 25%. Información obtenida de la Auto…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_servicios_financieros_asfi_2007_786ba5ee"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_servicios_financieros_asfi_2007_786ba5ee)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_servicios_financieros_asfi_2007_786ba5ee/metadata.json"
    title: "Metadatos de geonode:servicios_financieros_asfi_2007_786ba5ee en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_servicios_financieros_asfi_2007_786ba5ee/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de Servicios Financieros por Municipio a Diciembre 2007, Bolivia"
    alt_label:
      - "geonode:servicios_financieros_asfi_2007_786ba5ee"
      - "geodatosbolivia_planificacion_geobolivia_geonode_servicios_financieros_asfi_2007_786ba5ee"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_servicios_financieros_asfi_2007_786ba5ee/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6440351
      sha256: "ce8959b431a51a0282111fb58d8082f94099dbf7388f74688ef1334beafe522e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_servicios_financieros_asfi_2007_786ba5ee/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21890764
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_servicios_financieros_asfi_2007_786ba5ee/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1184234
      sha256: "a55cd6624fa7d488634be40477137473dfa8274413238001d544c5ecf8b68e79"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_servicios_financieros_asfi_2007_786ba5ee/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_servicios_financieros_asfi_2007_786ba5ee/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_servicios_financieros_asfi_2007_786ba5ee/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Cobertura de Servicios Financieros por Municipio a Diciembre 2007, Bolivia

Cobertura de servicios financieros por municipio en el territorio nacional hasta diciembre del año 2007, donde se observa 79 municipios con cobertura financiera (color verde) y 260 con nula cobertura financiera, la cobertura financiera en ese tiempo alcanzaba al 25%. Información obtenida de la Autoridad de Supervisión del Sistema Financiero (ASFI) al 16 de septiembre del 2019.

## Ficha técnica

- **Capa original:** `geonode:servicios_financieros_asfi_2007_786ba5ee`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_servicios_financieros_asfi_2007_786ba5ee`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_servicios_financieros_asfi_2007_786ba5ee)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 344
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_servicios_financieros_asfi_2007_786ba5ee/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_servicios_financieros_asfi_2007_786ba5ee) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_servicios_financieros_asfi_2007_786ba5ee`).
[^metadata]: Metadatos de geonode:servicios_financieros_asfi_2007_786ba5ee en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_servicios_financieros_asfi_2007_786ba5ee/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_servicios_financieros_asfi_2007_786ba5ee/datapackage.json`).
