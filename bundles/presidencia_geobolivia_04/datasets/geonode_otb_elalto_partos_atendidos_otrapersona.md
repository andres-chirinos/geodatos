---
type: "Dataset"
title: "Mapa de partos atendidos por otra persona de la Ciudad de El Alto por OTB's, 2005"
description: "Este mapa representa la distribución geográfica de un patrón centro periferia muy pronunciado, en los distritos periféricos mas del 10% de las mujeres se atienden con ayuda de otra persona (familiar, vecinos, etc.) sin asistencia médica especializada. por Organizaciones Territoriales de Base - OTB,…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_atendidos_otrapersona"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_atendidos_otrapersona)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_partos_atendidos_otrapersona/metadata.json"
    title: "Metadatos de geonode:otb_elalto_partos_atendidos_otrapersona en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_partos_atendidos_otrapersona/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de partos atendidos por otra persona de la Ciudad de El Alto por OTB's, 2005"
    alt_label:
      - "geonode:otb_elalto_partos_atendidos_otrapersona"
      - "geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_atendidos_otrapersona"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_atendidos_otrapersona/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 176324
      sha256: "41345dae2dfd92ed50d6eefa3c8973019e72c4188562f0207152507014044cd8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_atendidos_otrapersona/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 877196
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_atendidos_otrapersona/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_partos_atendidos_otrapersona/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_partos_atendidos_otrapersona/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_partos_atendidos_otrapersona/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.289177, -16.633429, -68.145406, -16.382223]
---

# Mapa de partos atendidos por otra persona de la Ciudad de El Alto por OTB's, 2005

Este mapa representa la distribución geográfica de un patrón centro periferia  muy pronunciado, en los distritos periféricos mas del 10% de las mujeres se atienden con ayuda de otra persona (familiar, vecinos, etc.) sin asistencia médica especializada. por Organizaciones Territoriales de Base - OTB, de la Ciudad de El Alto, elaborado en el estudio "El Alto Desde una Perspectiva Poblacional", desarrollado con datos del Censo de Población y Vivienda 2001, por la Secretaria Técnica del consejo de Población para el Desarrollo Sostenible - CODEPO, en el año 2005 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:otb_elalto_partos_atendidos_otrapersona`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_atendidos_otrapersona`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_atendidos_otrapersona)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 507
- **Extensión WGS84:** `[-68.289177, -16.633429, -68.145406, -16.382223]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_partos_atendidos_otrapersona/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_atendidos_otrapersona) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_atendidos_otrapersona`).
[^metadata]: Metadatos de geonode:otb_elalto_partos_atendidos_otrapersona en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_partos_atendidos_otrapersona/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_partos_atendidos_otrapersona/datapackage.json`).
