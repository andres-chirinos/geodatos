---
type: "Dataset"
title: "Población Afectada por Municipios a Causa de Lluvias al 18 de febrero 2019_ Bolivia"
description: "El mapa muestra la población afectada y damnificada en 48 municipios de 8 departamentos:Potosí, Santa Cruz, Tarija, Cochabamba, Chuquisaca, La Paz, Beni y Oruro, afectados por fuertes lluvias en el territorio nacional, haciendo un total de: 14.834 familias afectadas, 5.243 familias damnificadas, 16…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_19022019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_19022019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_19022019/metadata.json"
    title: "Metadatos de geonode:municipios_afectados_mdef_19022019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_19022019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población Afectada por Municipios a Causa de Lluvias al 18 de febrero 2019_ Bolivia"
    alt_label:
      - "geonode:municipios_afectados_mdef_19022019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_19022019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_19022019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1933793
      sha256: "23d2bc174cbe5cc4eb22ce1d0d0e30a72be13c509e0c82b908a47e0a5f3c1785"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_19022019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4206325
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_19022019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 173709
      sha256: "ec0498cd8ebbf6dd4813b7dda68d1287a58961f72931624479dc47cfae51de16"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_19022019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_19022019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_19022019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.067908, -22.56565, -62.807479, -11.849681]
---

# Población Afectada por Municipios a Causa de Lluvias al 18 de febrero 2019_ Bolivia

El mapa muestra la población afectada y damnificada en 48 municipios de 8 departamentos:Potosí, Santa Cruz, Tarija, Cochabamba, Chuquisaca, La Paz, Beni y Oruro, afectados por fuertes lluvias en el territorio nacional, haciendo un total de: 14.834 familias afectadas, 5.243 familias damnificadas, 16.184 hectáreas de cultivos perdidos, 59 viviendas destruidas, 24 personas fallecidas y 26 personas desaparecidas, reportados hasta el 18 de febrero del presente año. Información obtenida del reporte diario nacional de alerta y afectación Nº 29 del Viceministerio de Defensa Civil, a 18 de febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:municipios_afectados_mdef_19022019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_19022019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_19022019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 48
- **Extensión WGS84:** `[-69.067908, -22.56565, -62.807479, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_19022019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_19022019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_19022019`).
[^metadata]: Metadatos de geonode:municipios_afectados_mdef_19022019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_19022019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_19022019/datapackage.json`).
