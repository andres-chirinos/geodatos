---
type: "Dataset"
title: "Población Afectada por Departamentos a Causa de Lluvias al 04 de Mayo 2019_ Bolivia"
description: "El mapa muestra la población afectada y damnificada en los 9 departamentos: La Paz, Chuquisaca, Cochabamba, Santa Cruz, Potosí, Beni, Tarija, Oruro y Pando, afectados por fuertes lluvias en el territorio nacional, haciendo un total de: 65.760 familias afectadas, 33.365 familias damnificadas, 33.359…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_04052019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_04052019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_04052019/metadata.json"
    title: "Metadatos de geonode:departamentos_afectados_mdef_04052019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_04052019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población Afectada por Departamentos a Causa de Lluvias al 04 de Mayo 2019_ Bolivia"
    alt_label:
      - "geonode:departamentos_afectados_mdef_04052019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_04052019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_04052019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2401374
      sha256: "1f4334048a2ed302f30a27c1cd0f6a199f787d9eeb6b2b9bb4bde0cbec3f9dd1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_04052019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4919068
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_04052019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 195575
      sha256: "3c38bb7f98b9657716c5ca6d0d00cf46ff84a9caefc253b530ee6915b281c90a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_04052019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_04052019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_04052019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Población Afectada por Departamentos a Causa de Lluvias al 04 de Mayo 2019_ Bolivia

El mapa muestra la población afectada y damnificada en los 9 departamentos: La Paz, Chuquisaca, Cochabamba, Santa Cruz, Potosí, Beni, Tarija, Oruro y Pando, afectados por fuertes lluvias en el territorio nacional, haciendo un total de: 65.760 familias afectadas, 33.365 familias damnificadas, 33.359 hectáreas de cultivos perdidos, 250 viviendas destruidas, 35 personas fallecidas y 30 personas desaparecidas, reportados hasta el 04 de mayo del presente año. Información obtenida del reporte diario nacional de alerta y afectación Nº 105 del Viceministerio de Defensa Civil. Las familias afectadas por departamento son: La Paz 20.778, Chuquisaca 17.611, Cochabamba 10.800, Santa Cruz 7.528, Potosí 3.475, Beni 3.008, Tarija 1.585, Oruro 936 y Pando 39.

## Ficha técnica

- **Capa original:** `geonode:departamentos_afectados_mdef_04052019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_04052019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_04052019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_04052019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_04052019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_04052019`).
[^metadata]: Metadatos de geonode:departamentos_afectados_mdef_04052019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_04052019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_04052019/datapackage.json`).
