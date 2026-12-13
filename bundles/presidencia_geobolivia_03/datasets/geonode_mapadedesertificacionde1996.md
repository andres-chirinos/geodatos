---
type: "Dataset"
title: "Mapa de desertificación de suelos en Bolivia, 1996"
description: "El presente mapa determina los niveles de degradación de los recursos de la tierra clasificando en seis clases que van desde indice de desertificación grave a baja, comprende a la Cordillera Occidental o volcánica, Altiplano, Cordillera Oriental, Serranía del Subandino y la Llanura Chaqueña. Elabor…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mapadedesertificacionde1996"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mapadedesertificacionde1996)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mapadedesertificacionde1996/metadata.json"
    title: "Metadatos de geonode:mapadedesertificacionde1996 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mapadedesertificacionde1996/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de desertificación de suelos en Bolivia, 1996"
    alt_label:
      - "geonode:mapadedesertificacionde1996"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mapadedesertificacionde1996"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mapadedesertificacionde1996/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 357993
      sha256: "7cacc1e3f6c78da56b2642aff0b8978e16b58b612d4dc3fe119f22eca9aa9e1a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mapadedesertificacionde1996/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1022881
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mapadedesertificacionde1996/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 176109
      sha256: "0ef3a3fd4be985500b7b2505ff7b75da4240caedad5ab463b30ec18b5402ab65"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mapadedesertificacionde1996/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mapadedesertificacionde1996/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mapadedesertificacionde1996/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.040303, -22.91797, -57.697823, -14.236492]
---

# Mapa de desertificación de suelos en Bolivia, 1996

El presente mapa determina los niveles de degradación de los recursos de la tierra clasificando en seis clases que van desde indice de desertificación grave a baja, comprende a la Cordillera Occidental o volcánica, Altiplano, Cordillera Oriental, Serranía del Subandino y la Llanura Chaqueña. Elaborado por el Ministerio de Planificación del Desarrollo en el año 1996 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:mapadedesertificacionde1996`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mapadedesertificacionde1996`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mapadedesertificacionde1996)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 121
- **Extensión WGS84:** `[-70.040303, -22.91797, -57.697823, -14.236492]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mapadedesertificacionde1996/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mapadedesertificacionde1996) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mapadedesertificacionde1996`).
[^metadata]: Metadatos de geonode:mapadedesertificacionde1996 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mapadedesertificacionde1996/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mapadedesertificacionde1996/datapackage.json`).
