---
type: "Dataset"
title: "Eventos y Daños en Municipios por lluvias_ 05 febrero 2019_ Bolivia"
description: "El mapa muestra los eventos y daños producidos por lluvias fuertes en 21 municipios en 7 departamentos: La Paz, Beni, Cochabamba, Santa Cruz, Potosí, Chuquisaca y Tarija, reportados hasta la fecha 05 de febrero del presente año, estos eventos corresponden a: Inundación, Deslizamientos, Riadas y Des…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_05022019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_05022019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_eventos_mdef_05022019/metadata.json"
    title: "Metadatos de geonode:municipios_eventos_mdef_05022019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_eventos_mdef_05022019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Eventos y Daños en Municipios por lluvias_ 05 febrero 2019_ Bolivia"
    alt_label:
      - "geonode:municipios_eventos_mdef_05022019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_05022019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_05022019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1032202
      sha256: "8262b2bc3e099acc584a48141dae7357f08157df662697aeef965575ce5c296c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_05022019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2013384
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_05022019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 86002
      sha256: "ff7468e68a0c3f89642e33ca0f3e0c77f5e800cda5ab072045bc58e84239168d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_eventos_mdef_05022019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_eventos_mdef_05022019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_eventos_mdef_05022019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.519522, -21.99021, -63.595361, -12.003533]
---

# Eventos y Daños en Municipios por lluvias_ 05 febrero 2019_ Bolivia

El mapa muestra los eventos y daños producidos por lluvias fuertes en 21 municipios en 7 departamentos: La Paz, Beni, Cochabamba, Santa Cruz, Potosí, Chuquisaca y Tarija, reportados hasta la fecha 05 de febrero del presente año, estos eventos corresponden a: Inundación, Deslizamientos, Riadas y Desbordes, los daños son a: Viviendas, Cultivos, Caminos e Infraestructuras. Información obtenida del reporte diario nacional de alerta de riesgos y afectación SINAGER-SAT Nº 17 del Viceministerio de Defensa Civil, a febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:municipios_eventos_mdef_05022019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_05022019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_05022019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 21
- **Extensión WGS84:** `[-68.519522, -21.99021, -63.595361, -12.003533]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_eventos_mdef_05022019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_05022019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_05022019`).
[^metadata]: Metadatos de geonode:municipios_eventos_mdef_05022019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_eventos_mdef_05022019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_eventos_mdef_05022019/datapackage.json`).
