---
type: "Dataset"
title: "Mapa de tierras comunitarias de origen Bolivia_ 2009"
description: "El mapa identifica las tierras comunitarias de origen tituladas a junio de 2009, otorgando la propiedad colectiva sobre la tierra a favor de los pueblos y comunidades indígenas y originarios. Reconociendo su derecho a participar del uso y aprovechamiento sostenible de los recursos naturales renovab…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tcos_tituladas_junio_2009"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tcos_tituladas_junio_2009)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tcos_tituladas_junio_2009/metadata.json"
    title: "Metadatos de geonode:tcos_tituladas_junio_2009 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tcos_tituladas_junio_2009/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de tierras comunitarias de origen Bolivia_ 2009"
    alt_label:
      - "geonode:tcos_tituladas_junio_2009"
      - "geodatosbolivia_presidencia_geobolivia_geonode_tcos_tituladas_junio_2009"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tcos_tituladas_junio_2009/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 30663772
      sha256: "c48c3b1b76605a1b5e378525812479d4e1388f0d2d770e09b649fc09c71ac9c4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tcos_tituladas_junio_2009/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 71083237
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tcos_tituladas_junio_2009/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2576684
      sha256: "be28d4b32dccc79a2ba0c807e0f07c28367c5f8df1805c4363148c749828a781"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tcos_tituladas_junio_2009/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tcos_tituladas_junio_2009/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tcos_tituladas_junio_2009/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567822, -21.998798, -57.727509, -9.984266]
---

# Mapa de tierras comunitarias de origen Bolivia_ 2009

El mapa identifica las tierras comunitarias de origen tituladas a junio de 2009, otorgando la propiedad colectiva sobre la tierra a favor de los pueblos y comunidades indígenas y originarios. Reconociendo su derecho a participar del uso y aprovechamiento sostenible de los recursos naturales renovables existentes en ellas. Elaborado por el Sistema Nacional de Información para el Desarrollo (SNID) del Ministerio de Planificación del Desarrollo en el año 2009 a escala 1: 5500000.

## Ficha técnica

- **Capa original:** `geonode:tcos_tituladas_junio_2009`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_tcos_tituladas_junio_2009`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tcos_tituladas_junio_2009)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5604
- **Extensión WGS84:** `[-69.567822, -21.998798, -57.727509, -9.984266]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tcos_tituladas_junio_2009/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tcos_tituladas_junio_2009) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tcos_tituladas_junio_2009`).
[^metadata]: Metadatos de geonode:tcos_tituladas_junio_2009 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tcos_tituladas_junio_2009/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tcos_tituladas_junio_2009/datapackage.json`).
