---
type: "Dataset"
title: "Amenaza de deforestación Cuenca Coroico"
description: "El mapa muestra la amenaza de deforestación. La deforestación es una de las principales amenazas a los ecosistemas, impulsada principalmente por la expansión agrícola, la tala ilegal y el desarrollo urbano. Este proceso causa una pérdida significativa de biodiversidad, reduce la capacidad de los su…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deforestacion_cuenca_coroico_e4shh"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deforestacion_cuenca_coroico_e4shh)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_deforestacion_cuenca_coroico_e4shh/metadata.json"
    title: "Metadatos de infospie:layer_amenaza_de_deforestacion_cuenca_coroico_e4shh en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_deforestacion_cuenca_coroico_e4shh/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza de deforestación Cuenca Coroico"
    alt_label:
      - "infospie:layer_amenaza_de_deforestacion_cuenca_coroico_e4shh"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deforestacion_cuenca_coroico_e4shh"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deforestacion_cuenca_coroico_e4shh/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9548477
      sha256: "498bc498d380a96e17c00d777567187ac0d135de653383b6eb46d99bb2aad6b3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deforestacion_cuenca_coroico_e4shh/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 37246362
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deforestacion_cuenca_coroico_e4shh/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4265850
      sha256: "513bee18ce81ad6c1406849bf28c6e47535d466cbfccee21968d60ad40cba88c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_deforestacion_cuenca_coroico_e4shh/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_deforestacion_cuenca_coroico_e4shh/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_deforestacion_cuenca_coroico_e4shh/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538205, -16.420693, -67.226895, -15.099528]
---

# Amenaza de deforestación Cuenca Coroico

El mapa muestra la amenaza de deforestación. La deforestación es una de las principales amenazas a los ecosistemas, impulsada 
principalmente por la expansión agrícola, la tala ilegal y el desarrollo urbano. Este proceso causa una pérdida significativa de biodiversidad, reduce la capacidad de los suelos para almacenar agua y carbono, y contribuye al cambio climático. La deforestación también puede aumentar la vulnerabilidad de las comunidades locales a eventos climáticos extremos, como inundaciones y deslizamientos de tierra.
Este mapa muestra las áreas de amenaza de deforestación en la cuenca del Río Coroico durante el período 2001-2022. Las tonalidades indican la intensidad de la deforestación:
Muy alta (en rojo): Representa zonas con mayor pérdida de cobertura forestal, 
concentradas principalmente en las proximidades de municipios como Guanay, Teoponte, Caranavi y Coripata. Estas áreas son las más afectadas por actividades humanas como la agricultura, la expansión urbana y la extracción de recursos.
Alta a media (en tonos naranjas y amarillos): Muestran áreas con niveles moderados a deforestación, estas áreas suelen ubicarse cerca de caminos y ríos, lo que siguiera la presencia de actividad humana, áreas de agricultura, transporte tala o minería.
Baja y muy baja (en verde claro y oscuro): Zonas con mayor preservación de cobertura forestal, ubicadas principalmente en áreas montañosas

## Ficha técnica

- **Capa original:** `infospie:layer_amenaza_de_deforestacion_cuenca_coroico_e4shh`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deforestacion_cuenca_coroico_e4shh`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deforestacion_cuenca_coroico_e4shh)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9799
- **Extensión WGS84:** `[-68.538205, -16.420693, -67.226895, -15.099528]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_deforestacion_cuenca_coroico_e4shh/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deforestacion_cuenca_coroico_e4shh) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deforestacion_cuenca_coroico_e4shh`).
[^metadata]: Metadatos de infospie:layer_amenaza_de_deforestacion_cuenca_coroico_e4shh en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_deforestacion_cuenca_coroico_e4shh/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_deforestacion_cuenca_coroico_e4shh/datapackage.json`).
