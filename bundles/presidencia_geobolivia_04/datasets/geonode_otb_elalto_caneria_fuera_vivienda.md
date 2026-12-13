---
type: "Dataset"
title: "Mapa de acceso al agua potable mediante cañeria fuera de la vivienda de la Ciudad de El Alto por OTB's_ 2005"
description: "Este mapa nos muestra que los servicios básicos disponibles en la vivienda, son uno de los factores que puede afectar también la salud de la población tomando en cuenta que la relación centro - periferia está muy marcada, un 65% de las viviendas no tienen acceso directo al agua (11.3% no tiene agua…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_caneria_fuera_vivienda"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_caneria_fuera_vivienda)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_caneria_fuera_vivienda/metadata.json"
    title: "Metadatos de geonode:otb_elalto_caneria_fuera_vivienda en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_caneria_fuera_vivienda/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de acceso al agua potable mediante cañeria fuera de la vivienda de la Ciudad de El Alto por OTB's_ 2005"
    alt_label:
      - "geonode:otb_elalto_caneria_fuera_vivienda"
      - "geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_caneria_fuera_vivienda"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_caneria_fuera_vivienda/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 176222
      sha256: "5935422d3f4971bc28201320828ec81637942ae5590f9b743ed27f07917f5389"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_caneria_fuera_vivienda/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 871112
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_caneria_fuera_vivienda/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_caneria_fuera_vivienda/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_caneria_fuera_vivienda/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_caneria_fuera_vivienda/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.289177, -16.633429, -68.145406, -16.382223]
---

# Mapa de acceso al agua potable mediante cañeria fuera de la vivienda de la Ciudad de El Alto por OTB's_ 2005

Este mapa nos muestra que los servicios básicos disponibles en la vivienda, son uno de los factores que puede afectar también la salud de la población tomando en cuenta que la relación centro - periferia está muy marcada, un 65% de las viviendas no tienen acceso directo al agua (11.3% no tiene agua y 53.7% tienen acceso al agua mediante cañerias pero afurera de la vivienda), por Organizaciones Territoriales de Base - OTBs de la Ciudad de El Alto. Elaborado en el estudio "El Alto Desde una Perspectiva Poblacional", desarrollado con datos del Censo de Población y Vivienda 2001, por la Secretaria Técnica del consejo de Población para el Desarrollo Sostenible - CODEPO, en el año 2005 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:otb_elalto_caneria_fuera_vivienda`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_caneria_fuera_vivienda`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_caneria_fuera_vivienda)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 507
- **Extensión WGS84:** `[-68.289177, -16.633429, -68.145406, -16.382223]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_caneria_fuera_vivienda/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_caneria_fuera_vivienda) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_caneria_fuera_vivienda`).
[^metadata]: Metadatos de geonode:otb_elalto_caneria_fuera_vivienda en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_caneria_fuera_vivienda/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_caneria_fuera_vivienda/datapackage.json`).
