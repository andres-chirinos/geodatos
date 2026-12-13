---
type: "Dataset"
title: "Población Afectada por Departamentos a Causa de Lluvias al 23 de abril 2019_ Bolivia"
description: "El mapa muestra la población afectada y damnificada en los 9 departamentos: La Paz, Chuquisaca, Cochabamba, Santa Cruz, Potosí, Beni, Tarija, Oruro y Pando, afectados por fuertes lluvias en el territorio nacional, haciendo un total de: 65.580 familias afectadas, 33.365 familias damnificadas, 33.359…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_23042019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_23042019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_23042019/metadata.json"
    title: "Metadatos de geonode:departamentos_afectados_mdef_23042019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_23042019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población Afectada por Departamentos a Causa de Lluvias al 23 de abril 2019_ Bolivia"
    alt_label:
      - "geonode:departamentos_afectados_mdef_23042019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_23042019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_23042019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2401374
      sha256: "fd9de2535f18ee1d523845f4b3ea288a49f5ac6035ff6ed0eed88aa7cee91482"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_23042019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4919068
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_23042019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 195576
      sha256: "a8c981e70ab14274aa336dffa3148fbcf8ce5bce2b7135acb0a8d5c185c88992"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_23042019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_23042019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_23042019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Población Afectada por Departamentos a Causa de Lluvias al 23 de abril 2019_ Bolivia

El mapa muestra la población afectada y damnificada en los 9 departamentos: La Paz, Chuquisaca, Cochabamba, Santa Cruz, Potosí, Beni, Tarija, Oruro y Pando, afectados por fuertes lluvias en el territorio nacional, haciendo un total de: 65.580 familias afectadas, 33.365 familias damnificadas, 33.359 hectáreas de cultivos perdidos, 182 viviendas destruidas, 35 personas fallecidas y 26 personas desaparecidas, reportados hasta el 23 de abril del presente año. Información obtenida del reporte diario nacional de alerta y afectación Nº 87 del Viceministerio de Defensa Civil. Las familias afectadas por departamento son: La Paz 20.598, Chuquisaca 17.611, Cochabamba 10.800, Santa Cruz 7.528, Potosí 3.475, Beni 3.008, Tarija 1.585, Oruro 936 y Pando 39.

## Ficha técnica

- **Capa original:** `geonode:departamentos_afectados_mdef_23042019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_23042019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_23042019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_23042019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_23042019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_afectados_mdef_23042019`).
[^metadata]: Metadatos de geonode:departamentos_afectados_mdef_23042019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_23042019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_afectados_mdef_23042019/datapackage.json`).
