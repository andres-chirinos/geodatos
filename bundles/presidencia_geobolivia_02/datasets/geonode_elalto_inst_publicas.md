---
type: "Dataset"
title: "Mapa Instituciones Públicas del Municipio de El Alto 2015"
description: "La información geográfica muestra la ubicación y características de las Instituciones Publicas del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Munic…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_inst_publicas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_inst_publicas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_inst_publicas/metadata.json"
    title: "Metadatos de geonode:elalto_inst_publicas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_inst_publicas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Instituciones Públicas del Municipio de El Alto 2015"
    alt_label:
      - "geonode:elalto_inst_publicas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_inst_publicas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_inst_publicas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15221
      sha256: "1099eef9bb677ddc9e4c16e5188ce443d1b8b27a109fc0236745737616769eed"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_inst_publicas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 35643
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_inst_publicas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22620
      sha256: "94040ecca5b57f3b38a39d6efab1030127a2f89edda5d635bec0fd2631ca9073"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_inst_publicas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_inst_publicas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_inst_publicas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.229767, -16.569871, -68.148002, -16.480452]
---

# Mapa Instituciones Públicas del Municipio de El Alto 2015

La información geográfica muestra la ubicación y características de las Instituciones Publicas del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_inst_publicas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_inst_publicas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_inst_publicas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-68.229767, -16.569871, -68.148002, -16.480452]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_inst_publicas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_inst_publicas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_inst_publicas`).
[^metadata]: Metadatos de geonode:elalto_inst_publicas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_inst_publicas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_inst_publicas/datapackage.json`).
