---
type: "Dataset"
title: "Tasa de término neta de 6º de primaria del subsistema de educación regular según departamento y sexo_ periodo 2012 - 2022"
description: "Este indicador establece el número de estudiantes, por cada 100 personas de 11 años, que se promueven de sexto de primaria teniendo la edad teórica paracursar dicho año de escolaridad y que, por tanto, cuentan con los requisitos académicos para acceder a la educación secundaria en la siguiente gest…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasa6to_prim"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tasa6to_prim)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa6to_prim/metadata.json"
    title: "Metadatos de geonode:tasa6to_prim en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa6to_prim/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de término neta de 6º de primaria del subsistema de educación regular según departamento y sexo_ periodo 2012 - 2022"
    alt_label:
      - "geonode:tasa6to_prim"
      - "geodatosbolivia_presidencia_geobolivia_geonode_tasa6to_prim"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasa6to_prim/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2467865
      sha256: "dec0af3eb3827914a6e341a39e49eff2429f11fade3ae1f8e017c6b5fb16f32a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasa6to_prim/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5072642
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasa6to_prim/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 215361
      sha256: "7c70e94462f1575b6bbee97651564562f0f4372bc609be972ed649b1e29acd1c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa6to_prim/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa6to_prim/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa6to_prim/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# Tasa de término neta de 6º de primaria del subsistema de educación regular según departamento y sexo_ periodo 2012 - 2022

Este indicador establece el número de estudiantes, por cada 100 personas de 11 años, que se promueven de sexto de primaria teniendo la edad teórica paracursar dicho año de escolaridad y que, por tanto, cuentan con los requisitos académicos para acceder a la educación secundaria en la siguiente gestión conla edad teórica correspondiente (12 años de edad). Cuando la tasa alcanza un valor del 100% indica que toda la población con edad teórica de cursar sexto de primaria ha concluido satisfactoriamente dicho año de escolaridad. Esto significaría que todos los estudiantes de 11 años han cumplido sin alteraciones los itinerarios escolares esperados. Por otra parte, muestra que el sistema educativo ha tenido la capacidad suficiente para atender a la población de esa cohorte de edad.

## Ficha técnica

- **Capa original:** `geonode:tasa6to_prim`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_tasa6to_prim`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasa6to_prim)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa6to_prim/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tasa6to_prim) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasa6to_prim`).
[^metadata]: Metadatos de geonode:tasa6to_prim en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa6to_prim/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa6to_prim/datapackage.json`).
