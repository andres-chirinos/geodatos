---
type: "Dataset"
title: "Mosaico de fotografias aereas Region Valles III Fase 2, 2010"
description: "Cobertura de fotografías aéreas de la región de los valles de los Departamentos de Oruro (Provincias Pantaleon Dalence, Cercado, Poopo, Abaroa y Tomás Barron), Potosí (Provincias Chayanta, Alonzo de Ibañez, General Bernardino, Charcas, Rafael Bustillos y Cornelio Saavedra), Cochabamba (Provincia Bo…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase2_30cm_2010"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase2_30cm_2010)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase2_30cm_2010/metadata.json"
    title: "Metadatos de geonode:vallesiii_fase2_30cm_2010 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase2_30cm_2010/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mosaico de fotografias aereas Region Valles III Fase 2, 2010"
    alt_label:
      - "geonode:vallesiii_fase2_30cm_2010"
      - "geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase2_30cm_2010"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase2_30cm_2010/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 131419
      sha256: "4b5bc98c8517a0b7082389134866475780ca2b60c3e319eafc8290d3f4376e10"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase2_30cm_2010/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 800058
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase2_30cm_2010/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 97578
      sha256: "cb748daa48d206755e6b6728abe1ba404a0f0ddb32535f4a7e2a96cc0252af0c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase2_30cm_2010/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase2_30cm_2010/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase2_30cm_2010/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.705243, -19.690463, -64.77853, -17.301541]
---

# Mosaico de fotografias aereas Region Valles III Fase 2, 2010

Cobertura de fotografías aéreas de la región de los valles de los Departamentos de Oruro (Provincias Pantaleon Dalence, Cercado, Poopo, Abaroa y Tomás Barron), Potosí (Provincias Chayanta, Alonzo de Ibañez, General Bernardino, Charcas, Rafael Bustillos y Cornelio Saavedra), Cochabamba (Provincia Bolivar) y Chuquisaca (Provincias Oropeza y Yamparaez). Capturadas en el año 2010 por la Fase 2 del vuelo aerofotogramétrico (Region Valles III) con una resolución espacial de 30 centímetros.\\n\\nElaborado por el Servicio Nacional de Aerofotogrametría (SNA), única entidad autorizada para realizar este tipo de trabajo aéreo.

## Ficha técnica

- **Capa original:** `geonode:vallesiii_fase2_30cm_2010`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase2_30cm_2010`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase2_30cm_2010)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2062
- **Extensión WGS84:** `[-67.705243, -19.690463, -64.77853, -17.301541]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase2_30cm_2010/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase2_30cm_2010) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase2_30cm_2010`).
[^metadata]: Metadatos de geonode:vallesiii_fase2_30cm_2010 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase2_30cm_2010/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase2_30cm_2010/datapackage.json`).
