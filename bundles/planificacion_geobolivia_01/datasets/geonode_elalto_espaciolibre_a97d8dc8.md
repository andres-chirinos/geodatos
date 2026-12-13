---
type: "Dataset"
title: "Localización de espacios libres del Municipio El Alto (2015)"
description: "La información geográfica muestra la ubicación y característica de los espacios libres del Municipio del El Alto a escala 1:1000, obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_espaciolibre_a97d8dc8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_espaciolibre_a97d8dc8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_espaciolibre_a97d8dc8/metadata.json"
    title: "Metadatos de geonode:elalto_espaciolibre_a97d8dc8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_espaciolibre_a97d8dc8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de espacios libres del Municipio El Alto (2015)"
    alt_label:
      - "geonode:elalto_espaciolibre_a97d8dc8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_espaciolibre_a97d8dc8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_espaciolibre_a97d8dc8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10265
      sha256: "3897672caf4792175f56595abbc93f4c99f2c9766745c2360ffc29af6dcb20c3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_espaciolibre_a97d8dc8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28151
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_espaciolibre_a97d8dc8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20995
      sha256: "5bb32b84866ac8e036f7934392c9027c9b13c6e642ef0dfca226acd473d9fe99"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_espaciolibre_a97d8dc8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_espaciolibre_a97d8dc8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_espaciolibre_a97d8dc8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.23924, -16.569816, -68.147614, -16.525128]
---

# Localización de espacios libres del Municipio El Alto (2015)

La información geográfica muestra la ubicación y característica de los espacios libres del Municipio del El Alto a escala 1:1000, obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_espaciolibre_a97d8dc8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_espaciolibre_a97d8dc8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_espaciolibre_a97d8dc8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 53
- **Extensión WGS84:** `[-68.23924, -16.569816, -68.147614, -16.525128]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_espaciolibre_a97d8dc8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_espaciolibre_a97d8dc8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_espaciolibre_a97d8dc8`).
[^metadata]: Metadatos de geonode:elalto_espaciolibre_a97d8dc8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_espaciolibre_a97d8dc8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_espaciolibre_a97d8dc8/datapackage.json`).
