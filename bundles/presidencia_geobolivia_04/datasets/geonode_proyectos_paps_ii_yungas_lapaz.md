---
type: "Dataset"
title: "Proyectos PAPS II Yungas - La Paz FONADIN_ Bolivia 2018"
description: "El mapa muestra la localización de los 87 proyectos del \"Programa de Apoyo a la Política Sectorial para implementar la Estrategia Nacional de Desarrollo Integral con Coca\" (PAPS II) de las gestiones 2014 al 2018, en los municipios del Departamento de La Paz : Coroico, Coripata, Chulumani, Irupana,…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_paps_ii_yungas_lapaz/metadata.json"
    title: "Metadatos de geonode:proyectos_paps_ii_yungas_lapaz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_paps_ii_yungas_lapaz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos PAPS II Yungas - La Paz FONADIN_ Bolivia 2018"
    alt_label:
      - "geonode:proyectos_paps_ii_yungas_lapaz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11960
      sha256: "b1f77e26bc44f58ac8e59c67e86eba3c8cbf61a6c212bf3ba811bfb2c44f3a8f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 36820
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26659
      sha256: "8a1aa00d43822f96115768da2afec095e2cae6691fc41037d024cb71d2fdfefe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_paps_ii_yungas_lapaz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_paps_ii_yungas_lapaz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_paps_ii_yungas_lapaz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.110337, -16.839948, -66.999432, -15.559086]
---

# Proyectos PAPS II Yungas - La Paz FONADIN_ Bolivia 2018

El mapa muestra la localización de los 87 proyectos del "Programa de Apoyo a la Política Sectorial para implementar la Estrategia Nacional de Desarrollo Integral con Coca" (PAPS II) de las gestiones 2014 al 2018, en los municipios del Departamento de La Paz : Coroico, Coripata, Chulumani, Irupana, Yanacachi, Cajuata, Palos Blancos, Alto Beni, Caravani, La Asunta, Licoma y Mancomunidad Yungas, los proyectos están referidos a: Agua Potable, Café, Procesadora de Mango, Apícola, Aulas Educativas, Tinglado, etc.. , información obtenida del Fondo Nacional de Desarrollo Integral (FONADIN).

## Ficha técnica

- **Capa original:** `geonode:proyectos_paps_ii_yungas_lapaz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 87
- **Extensión WGS84:** `[-68.110337, -16.839948, -66.999432, -15.559086]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_paps_ii_yungas_lapaz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz`).
[^metadata]: Metadatos de geonode:proyectos_paps_ii_yungas_lapaz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_paps_ii_yungas_lapaz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_paps_ii_yungas_lapaz/datapackage.json`).
