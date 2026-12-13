---
type: "Dataset"
title: "Población Afectada por Municipios a Causa de Lluvias al 23 de abril 2019_ Bolivia"
description: "El mapa muestra la población afectada y damnificada en 116 municipios de 9 departamentos:Potosí, Santa Cruz, Tarija, Cochabamba, Chuquisaca, La Paz, Beni, Oruro y Pando, afectados por fuertes lluvias en el territorio nacional, haciendo un total de: 65.580 familias afectadas, 33.365 familias damnifi…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_23042019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_23042019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_23042019/metadata.json"
    title: "Metadatos de geonode:municipios_afectados_mdef_23042019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_23042019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población Afectada por Municipios a Causa de Lluvias al 23 de abril 2019_ Bolivia"
    alt_label:
      - "geonode:municipios_afectados_mdef_23042019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_23042019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_23042019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3826418
      sha256: "caa3ea7b1e8919075b70c7402d29054947e4ec7394081eb51f6249c1cc5c5d84"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_23042019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8785791
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_23042019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 522108
      sha256: "fc7d6dd8c68fdfafb99bab6e98f14feace0167caa7c8e1618c0b733f9c66cbdd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_23042019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_23042019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_23042019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -22.56565, -58.870367, -10.313477]
---

# Población Afectada por Municipios a Causa de Lluvias al 23 de abril 2019_ Bolivia

El mapa muestra la población afectada y damnificada en 116 municipios de 9 departamentos:Potosí, Santa Cruz, Tarija, Cochabamba, Chuquisaca, La Paz, Beni, Oruro y Pando, afectados por fuertes lluvias en el territorio nacional, haciendo un total de: 65.580 familias afectadas, 33.365 familias damnificadas, 33.359 hectáreas de cultivos perdidos, 182 viviendas destruidas, 35 personas fallecidas y 26 personas desaparecidas, reportados hasta el 23 de abril del presente año. Información obtenida del reporte diario nacional de alerta y afectación Nº 87 del Viceministerio de Defensa Civil.

## Ficha técnica

- **Capa original:** `geonode:municipios_afectados_mdef_23042019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_23042019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_23042019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 117
- **Extensión WGS84:** `[-69.468839, -22.56565, -58.870367, -10.313477]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_23042019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_23042019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_23042019`).
[^metadata]: Metadatos de geonode:municipios_afectados_mdef_23042019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_23042019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_23042019/datapackage.json`).
