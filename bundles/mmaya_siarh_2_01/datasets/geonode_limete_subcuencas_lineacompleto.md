---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Subcuencas"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra las subcuencas dendro de la cuenca lago Poopo delimitado por el metodo Pfafstetter, en el marco del Plan Director de la Cuenca del Lago Poopó."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limete_subcuencas_lineacompleto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_limete_subcuencas_lineacompleto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limete_subcuencas_lineacompleto/metadata.json"
    title: "Metadatos de geonode:limete_subcuencas_lineacompleto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limete_subcuencas_lineacompleto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Subcuencas"
    alt_label:
      - "geonode:limete_subcuencas_lineacompleto"
      - "geodatosbolivia_mmaya_siarh_2_geonode_limete_subcuencas_lineacompleto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limete_subcuencas_lineacompleto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 370583
      sha256: "3aee768f9dfa7e9206c7a289361f5f790882213c11a6df71000f695c8922e355"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limete_subcuencas_lineacompleto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 740536
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limete_subcuencas_lineacompleto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 93566
      sha256: "511a15e267f88c14e1ab2e609e90c4729aa3438da4708f65c2e0e756b7942e3e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limete_subcuencas_lineacompleto/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limete_subcuencas_lineacompleto/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limete_subcuencas_lineacompleto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.063776, -20.015099, -66.343821, -17.134192]
---

# Plan Director Cuenca Lago Poopó - Subcuencas

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra las subcuencas dendro de la cuenca lago Poopo delimitado por el metodo Pfafstetter, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:limete_subcuencas_lineacompleto`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_limete_subcuencas_lineacompleto`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limete_subcuencas_lineacompleto)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 144
- **Extensión WGS84:** `[-68.063776, -20.015099, -66.343821, -17.134192]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limete_subcuencas_lineacompleto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_limete_subcuencas_lineacompleto) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limete_subcuencas_lineacompleto`).
[^metadata]: Metadatos de geonode:limete_subcuencas_lineacompleto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limete_subcuencas_lineacompleto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limete_subcuencas_lineacompleto/datapackage.json`).
