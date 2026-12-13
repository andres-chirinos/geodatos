---
type: "Dataset"
title: "Catastro y RUAT"
description: "Capa vectorial catastro:TributoCatastroRuat1 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tributocatastroruat1/metadata.json"
    title: "Metadatos de catastro:TributoCatastroRuat1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tributocatastroruat1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Catastro y RUAT"
    alt_label:
      - "catastro:TributoCatastroRuat1"
      - "geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5341534
      sha256: "9ed2393f89875facb1f2074715efa4e1fabb048dac1d565d9613364524010b93"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 55557939
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1921794
      sha256: "3888a0bb95bff0db4bd3c1ce84796fc6e646dddd4093b44d50e31e05700d6e2c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tributocatastroruat1/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tributocatastroruat1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tributocatastroruat1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170894, -16.607845, -68.017059, -16.287241]
---

# Catastro y RUAT

Capa vectorial catastro:TributoCatastroRuat1 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:TributoCatastroRuat1`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat1`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat1)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.170894, -16.607845, -68.017059, -16.287241]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tributocatastroruat1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat1) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat1`).
[^metadata]: Metadatos de catastro:TributoCatastroRuat1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tributocatastroruat1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tributocatastroruat1/datapackage.json`).
