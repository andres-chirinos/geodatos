---
type: "Dataset"
title: "Mapa de Viviendas sin energia eléctrica de la Ciudad de El Alto por OTB's, 2005"
description: "Este mapa nos muestra en promedio, el 14,8% de las viviendas no tienen energía eléctrica, mas del 40% en los distritos 7,8 y rural, por Organizaciones Territoriales de Base - OTBs de la Ciudad de El Alto. Elaborado en el estudio \"El Alto Desde una Perspectiva Poblacional\", desarrollado con datos de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_sin_energia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_sin_energia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_sin_energia/metadata.json"
    title: "Metadatos de geonode:otb_elalto_sin_energia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_sin_energia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Viviendas sin energia eléctrica de la Ciudad de El Alto por OTB's, 2005"
    alt_label:
      - "geonode:otb_elalto_sin_energia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_sin_energia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_sin_energia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 176038
      sha256: "29fa001f7f9e9b3ef10a2a2b03dd4f550cc7de987e1c1febaac71bf60f906f3e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_sin_energia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 859958
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_sin_energia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 120329
      sha256: "6c2807929d95bc01fbf7facd07cf44724790cca41477c23459e17d5528fc1d87"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_sin_energia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_sin_energia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_sin_energia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.289177, -16.633429, -68.145406, -16.382223]
---

# Mapa de Viviendas sin energia eléctrica de la Ciudad de El Alto por OTB's, 2005

Este mapa nos muestra en promedio, el 14,8% de las viviendas no tienen energía eléctrica, mas del 40% en los distritos 7,8 y rural, por Organizaciones Territoriales de Base - OTBs de la Ciudad de El Alto. Elaborado en el estudio "El Alto Desde una Perspectiva Poblacional", desarrollado con datos del Censo de Población y Vivienda 2001, por la Secretaria Técnica del consejo de Población para el Desarrollo Sostenible - CODEPO, en el año 2005 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:otb_elalto_sin_energia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_sin_energia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_sin_energia)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 507
- **Extensión WGS84:** `[-68.289177, -16.633429, -68.145406, -16.382223]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_sin_energia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_sin_energia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_sin_energia`).
[^metadata]: Metadatos de geonode:otb_elalto_sin_energia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_sin_energia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_sin_energia/datapackage.json`).
