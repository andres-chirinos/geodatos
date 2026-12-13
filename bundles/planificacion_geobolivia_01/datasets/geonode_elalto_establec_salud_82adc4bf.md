---
type: "Dataset"
title: "Establecimientos de Salud Municipio El Alto (2015)"
description: "Información geoespacial de la muestra la distribución de los establecimientos de salud en el Municipio de El Alto. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_establec_salud_82adc4bf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_establec_salud_82adc4bf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_establec_salud_82adc4bf/metadata.json"
    title: "Metadatos de geonode:elalto_establec_salud_82adc4bf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_establec_salud_82adc4bf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos de Salud Municipio El Alto (2015)"
    alt_label:
      - "geonode:elalto_establec_salud_82adc4bf"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_establec_salud_82adc4bf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_establec_salud_82adc4bf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14187
      sha256: "df197eee0dc7d113021971003bda3fc9fc31b426bd787459446da8e3be1e1be1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_establec_salud_82adc4bf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39925
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_establec_salud_82adc4bf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27334
      sha256: "706d9c42fc90f0c5c5bf11723dcd39281be73de8c5ae73d9548ef67eba7a164f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_establec_salud_82adc4bf/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_establec_salud_82adc4bf/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_establec_salud_82adc4bf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.278438, -16.624379, -68.150747, -16.457855]
---

# Establecimientos de Salud Municipio El Alto (2015)

Información geoespacial de la muestra la distribución de los establecimientos de salud en el Municipio de El Alto. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_establec_salud_82adc4bf`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_establec_salud_82adc4bf`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_establec_salud_82adc4bf)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 60
- **Extensión WGS84:** `[-68.278438, -16.624379, -68.150747, -16.457855]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_establec_salud_82adc4bf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_establec_salud_82adc4bf) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_establec_salud_82adc4bf`).
[^metadata]: Metadatos de geonode:elalto_establec_salud_82adc4bf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_establec_salud_82adc4bf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_establec_salud_82adc4bf/datapackage.json`).
