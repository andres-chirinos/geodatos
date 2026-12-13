---
type: "Dataset"
title: "Población Afectada por Departamentos a Causa de Lluvias al 18 de febrero 2019_ Bolivia"
description: "El mapa muestra la población afectada y damnificada en los 8 departamentos: Potosí, Santa Cruz, Tarija, Cochabamba, Chuquisaca, La Paz, Beni y Oruro, menos Pando, afectados por fuertes lluvias en el territorio nacional, haciendo un total de: 14.834 familias afectadas, 5.243 familias damnificadas, 1…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_19022019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_19022019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_19022019/metadata.json"
    title: "Metadatos de geonode:departamentos_afectados_mdef_19022019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_19022019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población Afectada por Departamentos a Causa de Lluvias al 18 de febrero 2019_ Bolivia"
    alt_label:
      - "geonode:departamentos_afectados_mdef_19022019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_19022019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_19022019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2401360
      sha256: "b17114759af740254f5735878905f397eb312095213c9d8750e66e8e551b4105"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_19022019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4919042
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_19022019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 194820
      sha256: "5b96bb5e0aea0878ca9dc883230982fe309d363b309ebc0f1c1a519e99af636a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_19022019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_19022019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_19022019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Población Afectada por Departamentos a Causa de Lluvias al 18 de febrero 2019_ Bolivia

El mapa muestra la población afectada y damnificada en los 8 departamentos: Potosí, Santa Cruz, Tarija, Cochabamba, Chuquisaca, La Paz, Beni y Oruro, menos Pando, afectados por fuertes lluvias en el territorio nacional, haciendo un total de: 14.834 familias afectadas, 5.243 familias damnificadas, 16.184 hectáreas de cultivos perdidos, 59 viviendas destruidas, 24 personas fallecidas y 26 personas desaparecidas, reportados hasta el 18 de febrero del presente año. Las familias afectadas por departamento son: La Paz 4.774, Santa Cruz 4.260, Beni 2.232, Chuquisaca 1.911, Tarija 818, Oruro 446, Potosí 202 y Cochabamba 191. Información obtenida del reporte diario nacional de alerta y afectación Nº 29 del Viceministerio de Defensa Civil, a 18 de febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:departamentos_afectados_mdef_19022019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_19022019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_19022019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_19022019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_19022019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_19022019`).
[^metadata]: Metadatos de geonode:departamentos_afectados_mdef_19022019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_19022019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_19022019/datapackage.json`).
