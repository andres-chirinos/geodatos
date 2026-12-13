---
type: "Dataset"
title: "Mapa de Fábricas Municipio El Alto 2015"
description: "Este mapa localiza las fábricas que están en el Municipio de El Alto, las fábricas también denominadas planta industrial o recinto fabril, es un lugar físico, abastecido de máquinas, herramientas o espacio, necesarios para la elaboración de algún objeto, material o servicio. Información obtenida de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_fabrica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_fabrica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_fabrica/metadata.json"
    title: "Metadatos de geonode:elalto_fabrica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_fabrica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Fábricas Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_fabrica"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_fabrica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_fabrica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13124
      sha256: "459dc6f76cc77591400ef068e89d5480734ea67c803107e7fc9335553fd4161d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_fabrica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27773
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_fabrica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23381
      sha256: "c188b148d4b493efbba78b468587f39ed2985bebb778134d62f74d4903211a97"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_fabrica/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_fabrica/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_fabrica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.234954, -16.568166, -68.168698, -16.487928]
---

# Mapa de Fábricas Municipio El Alto 2015

Este mapa localiza las fábricas que están en el Municipio de El Alto, las fábricas también denominadas planta industrial o recinto fabril, es un lugar físico, abastecido de máquinas, herramientas o espacio, necesarios para la elaboración de algún objeto, material o servicio. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_fabrica`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_fabrica`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_fabrica)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 40
- **Extensión WGS84:** `[-68.234954, -16.568166, -68.168698, -16.487928]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_fabrica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_fabrica) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_fabrica`).
[^metadata]: Metadatos de geonode:elalto_fabrica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_fabrica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_fabrica/datapackage.json`).
