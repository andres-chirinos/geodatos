---
type: "Dataset"
title: "Población Afectada por Municipios a Causa de Lluvias al 07 de marzo 2019_ Bolivia"
description: "El mapa muestra la población afectada y damnificada en 69 municipios de 8 departamentos:Potosí, Santa Cruz, Tarija, Cochabamba, Chuquisaca, La Paz, Beni y Oruro, afectados por fuertes lluvias en el territorio nacional, haciendo un total de: 19.939 familias afectadas, 6.657 familias damnificadas, 19…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_06032019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_06032019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_06032019/metadata.json"
    title: "Metadatos de geonode:municipios_afectados_mdef_06032019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_06032019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población Afectada por Municipios a Causa de Lluvias al 07 de marzo 2019_ Bolivia"
    alt_label:
      - "geonode:municipios_afectados_mdef_06032019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_06032019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_06032019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2443429
      sha256: "695c6387d7c2be27aa3602868517e5555343e6057105b0f350bbde19562a4bdf"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_06032019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5326406
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_06032019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 217042
      sha256: "8c53b08d52bd861dbf47bced34322d409cea5b7b860a5c0b4db64910b9b05ccc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_06032019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_06032019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_06032019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.142341, -22.56565, -62.807479, -11.849681]
---

# Población Afectada por Municipios a Causa de Lluvias al 07 de marzo 2019_ Bolivia

El mapa muestra la población afectada y damnificada en 69 municipios de 8 departamentos:Potosí, Santa Cruz, Tarija, Cochabamba, Chuquisaca, La Paz, Beni y Oruro, afectados por fuertes lluvias en el territorio nacional, haciendo un total de: 19.939 familias afectadas, 6.657 familias damnificadas, 19.058 hectáreas de cultivos perdidos, 182 viviendas destruidas, 30 personas fallecidas y 27 personas desaparecidas, reportados hasta el 07 de marzo del presente año. Información obtenida del reporte diario nacional de alerta y afectación Nº 42 del Viceministerio de Defensa Civil.

## Ficha técnica

- **Capa original:** `geonode:municipios_afectados_mdef_06032019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_06032019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_06032019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 69
- **Extensión WGS84:** `[-69.142341, -22.56565, -62.807479, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_06032019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_06032019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_06032019`).
[^metadata]: Metadatos de geonode:municipios_afectados_mdef_06032019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_06032019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_06032019/datapackage.json`).
