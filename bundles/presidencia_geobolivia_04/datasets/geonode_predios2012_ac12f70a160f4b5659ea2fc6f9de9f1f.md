---
type: "Dataset"
title: "INRA_Propiedades Tituladas - Gestión 2012"
description: "Información geográfica del mosaico de propiedades tituladas a nivel nacional, mismos que cuentan con título ejecutorial emitido por el Instituto Nacional de Reforma Agraria (INRA) en el proceso de saneamiento de la propiedad agraria en Bolivia. El saneamiento de tierras en Bolivia es el procedimien…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f/metadata.json"
    title: "Metadatos de geonode:predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "INRA_Propiedades Tituladas - Gestión 2012"
    alt_label:
      - "geonode:predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f"
      - "geodatosbolivia_presidencia_geobolivia_geonode_predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 247245596
      sha256: "6880ef79155e943a4b8bd2675c9e02c9e3bda9733bb79107d1202add9b4b6141"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 747771025
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 49020025
      sha256: "7028370df50768213376aca5ee7402af296ee8790879f4201bc8070e23aa696e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.57409, -22.905584, -57.713896, -9.703005]
---

# INRA_Propiedades Tituladas - Gestión 2012

Información geográfica del mosaico de propiedades tituladas a nivel nacional, mismos que cuentan con título ejecutorial emitido por el Instituto Nacional de Reforma Agraria (INRA) en el proceso de saneamiento de la propiedad agraria en Bolivia. El saneamiento de tierras en Bolivia es el procedimiento técnico-jurídico transitorio destinado a regularizar y perfeccionar el derecho de la propiedad agraria y se ejecuta de oficio o a pedido de parte. Datos actualizados a diciembre de 2012 por el INRA.

## Ficha técnica

- **Capa original:** `geonode:predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 304754
- **Extensión WGS84:** `[-69.57409, -22.905584, -57.713896, -9.703005]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f`).
[^metadata]: Metadatos de geonode:predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_predios2012_ac12f70a160f4b5659ea2fc6f9de9f1f/datapackage.json`).
