---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní - Cuencas Nivel 6"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra las Cuencas Nivel 6 elaborados en base a la metodología PFAFSTETTER, en el marco del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_nivel6_pfafstetter"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuencas_nivel6_pfafstetter)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_nivel6_pfafstetter/metadata.json"
    title: "Metadatos de geonode:cuencas_nivel6_pfafstetter en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_nivel6_pfafstetter/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní - Cuencas Nivel 6"
    alt_label:
      - "geonode:cuencas_nivel6_pfafstetter"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cuencas_nivel6_pfafstetter"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_nivel6_pfafstetter/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1187459
      sha256: "4bb8c54f519049f07d14d374a1aaec67258dcd22d52bbe279a3484be5c99e995"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_nivel6_pfafstetter/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2781672
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_nivel6_pfafstetter/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 102931
      sha256: "f2f4860d6bde3beed08e5919ab33000e4275fd9ae9b174371fadf6e30550c3e5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_nivel6_pfafstetter/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_nivel6_pfafstetter/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_nivel6_pfafstetter/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.488274, -18.554223, -63.466015, -15.969997]
---

# Plan Director Cuenca Río Yapacaní - Cuencas Nivel 6

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra las Cuencas Nivel 6 elaborados en base a la metodología PFAFSTETTER, en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:cuencas_nivel6_pfafstetter`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cuencas_nivel6_pfafstetter`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_nivel6_pfafstetter)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-64.488274, -18.554223, -63.466015, -15.969997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_nivel6_pfafstetter/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuencas_nivel6_pfafstetter) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_nivel6_pfafstetter`).
[^metadata]: Metadatos de geonode:cuencas_nivel6_pfafstetter en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_nivel6_pfafstetter/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_nivel6_pfafstetter/datapackage.json`).
