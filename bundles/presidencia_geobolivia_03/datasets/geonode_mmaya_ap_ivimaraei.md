---
type: "Dataset"
title: "Área Natural de Manejo Integrado Municipal \"Ivi Maraei\" - GAM Machareti"
description: "Información geográfica del Área Natural de Manejo Integrado Municipal \"Ivi Maraei\" creada mediante la Ley Municipal Nº 27/2015 del 09 de octubre de 2015; ubicada en la jurisdicción del municipio de Macharetí del departamento de Chuquisaca. Es considerado de vital importancia para asegurar las fuent…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_ivimaraei"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_ivimaraei)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_ivimaraei/metadata.json"
    title: "Metadatos de geonode:mmaya_ap_ivimaraei en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_ivimaraei/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Natural de Manejo Integrado Municipal \"Ivi Maraei\" - GAM Machareti"
    alt_label:
      - "geonode:mmaya_ap_ivimaraei"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_ivimaraei"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_ivimaraei/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13591
      sha256: "f5e5463e6ebe0551c35730d005b0b182673adee0e5717c17415c0af2e58a55fb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_ivimaraei/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24081
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_ivimaraei/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23079
      sha256: "6d194783c5ea6210e07099ec76dca12440f2345af590970eab232749496b7961"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_ivimaraei/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_ivimaraei/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_ivimaraei/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.614899, -21.0037, -63.276761, -20.393087]
---

# Área Natural de Manejo Integrado Municipal "Ivi Maraei" - GAM Machareti

Información geográfica del Área Natural de Manejo Integrado Municipal "Ivi Maraei" creada mediante la Ley Municipal Nº 27/2015 del 09 de octubre de 2015; ubicada en la jurisdicción del municipio de Macharetí del departamento de Chuquisaca. Es considerado de vital importancia para asegurar las fuentes de recarga hídrica de la zona y las múltiples funciones ambientales que proveen bienestar a la población. Está categorizada como Área Natural de Manejo Integrado, la cual tiene como objeto compatibilizar la conservación de la diversidad biológica y el desarrollo sostenible de la población local.

## Ficha técnica

- **Capa original:** `geonode:mmaya_ap_ivimaraei`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_ivimaraei`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_ivimaraei)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.614899, -21.0037, -63.276761, -20.393087]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_ivimaraei/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_ivimaraei) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_ivimaraei`).
[^metadata]: Metadatos de geonode:mmaya_ap_ivimaraei en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_ivimaraei/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_ivimaraei/datapackage.json`).
